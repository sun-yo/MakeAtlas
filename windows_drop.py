"""Receive Windows Explorer file drops in a Tk window."""

import ctypes
from ctypes import wintypes


WM_DROPFILES = 0x0233
WM_NCDESTROY = 0x0082


def enable_file_drops(root, on_drop):
    shell = ctypes.WinDLL("shell32")
    controls = ctypes.WinDLL("comctl32")
    pointer = ctypes.c_size_t
    result = ctypes.c_ssize_t
    hwnd, uint = wintypes.HWND, wintypes.UINT
    subclass_proc = ctypes.WINFUNCTYPE(result, hwnd, uint, pointer, result, pointer, pointer)

    shell.DragAcceptFiles.argtypes = (hwnd, wintypes.BOOL)
    shell.DragAcceptFiles.restype = None
    shell.DragQueryFileW.argtypes = (wintypes.HANDLE, uint, wintypes.LPWSTR, uint)
    shell.DragQueryFileW.restype = uint
    shell.DragFinish.argtypes = (wintypes.HANDLE,)
    shell.DragFinish.restype = None
    controls.SetWindowSubclass.argtypes = (hwnd, subclass_proc, pointer, pointer)
    controls.SetWindowSubclass.restype = wintypes.BOOL
    controls.RemoveWindowSubclass.argtypes = (hwnd, subclass_proc, pointer)
    controls.RemoveWindowSubclass.restype = wintypes.BOOL
    controls.DefSubclassProc.argtypes = (hwnd, uint, pointer, result)
    controls.DefSubclassProc.restype = result

    pending = []

    @subclass_proc
    def receive(window, message, wparam, lparam, subclass_id, _data):
        if message == WM_DROPFILES:
            paths = []
            try:
                count = shell.DragQueryFileW(wparam, 0xFFFFFFFF, None, 0)
                for index in range(count):
                    length = shell.DragQueryFileW(wparam, index, None, 0)
                    buffer = ctypes.create_unicode_buffer(length + 1)
                    if shell.DragQueryFileW(wparam, index, buffer, len(buffer)):
                        paths.append(buffer.value)
            finally:
                shell.DragFinish(wparam)
            if paths:
                pending.extend(paths)
            return 0
        if message == WM_NCDESTROY:
            controls.RemoveWindowSubclass(window, receive, subclass_id)
        return controls.DefSubclassProc(window, message, wparam, lparam)

    # Tk's window-manager frame is the outer window Explorer drops onto.
    root.update_idletasks()
    frame = int(root.wm_frame(), 0)
    if not controls.SetWindowSubclass(frame, receive, 1, 0):
        raise OSError("Could not register the Windows file drop handler.")
    shell.DragAcceptFiles(frame, True)
    # Process drops after Tk returns from native message dispatch.
    def dispatch():
        if pending:
            paths = pending[:]
            pending.clear()
            on_drop(paths)
        root.after(80, dispatch)

    root.after(80, dispatch)
    return receive
