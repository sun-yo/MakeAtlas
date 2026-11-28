"""Tkinter interface for TextPacker."""
import argparse
from dataclasses import asdict
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

from PIL import Image, ImageTk

from textpacker import (
    EXTENSIONS, PIXEL_FORMATS, TEXTURE_FORMATS, Options, collect, export_variants,
    pack_variants, parse_variants, render,
)


from engine_formats import EXTENSIONS as DATA_EXTENSIONS
from unpacker import unpack
from localization import LANGUAGES, LocalizedError, error_message, translate


class Window:
    def __init__(self, root, name="TextPacker"):
        self.root = root
        self.name = name
        self.language = "zh-CN"
        self.localized = []
        self.language_choice = tk.StringVar(value=self.language)
        self.set_title()
        root.geometry("1160x780")
        root.minsize(1067, 680)
        self.worker = ThreadPoolExecutor(max_workers=1)
        self.paths = []
        self.pages = []
        self.groups = []
        self.scale = 1
        self.index = 0
        self.options = Options()
        self.photo = None

        self.toolbar = ttk.Frame(root, padding=8)
        self.toolbar.pack(fill="x")
        self.buttons = []
        self.busy = False
        self.preview_job = None
        menu = tk.Menu(root, tearoff=False)
        root.configure(menu=menu)
        file_menu = tk.Menu(menu, tearoff=False)
        menu.add_cascade(menu=file_menu)
        self.localize("文件", lambda text: menu.entryconfigure(0, label=text))
        for key, action in [
            ("打开项目", self.open_project), ("保存项目", self.save_project),
            (None, None), ("发布图集", self.save), ("拆分图集", self.split),
            (None, None), ("退出", root.destroy),
        ]:
            if key is None:
                file_menu.add_separator()
                continue
            file_menu.add_command(command=action)
            index = file_menu.index("end")
            self.localize(key, lambda text, index=index: file_menu.entryconfigure(index, label=text))
        languages = tk.Menu(menu, tearoff=False)
        menu.add_cascade(menu=languages)
        self.localize("语言", lambda text: menu.entryconfigure(1, label=text))
        for code, name in LANGUAGES.items():
            languages.add_radiobutton(label=name, variable=self.language_choice, value=code,
                                      command=self.change_language)

        for index, (key, action) in enumerate([
            ("打开项目", self.open_project), ("保存项目", self.save_project),
            ("添加图片", self.add_images), ("添加文件夹", self.add_folder),
            ("移除所选", self.remove), ("清空", self.clear),
            ("生成预览", self.build), ("发布图集", self.save), ("拆分图集", self.split),
        ]):
            button = self.widget(ttk.Button, self.toolbar, key, command=action)
            button.grid(row=0, column=index, sticky="ew", padx=3, pady=2)
            self.buttons.append(button)

        panes = ttk.Panedwindow(root, orient="horizontal")
        panes.pack(fill="both", expand=True, padx=8)
        sidebar = ttk.Frame(panes)
        panes.add(sidebar, weight=1)
        self.widget(ttk.Label, sidebar, "素材路径（文件夹会递归读取）", wraplength=175).pack(anchor="w")
        self.listbox = tk.Listbox(sidebar, selectmode="extended", width=33)
        self.listbox.pack(fill="both", expand=True)
        scroll = ttk.Scrollbar(sidebar, orient="horizontal", command=self.listbox.xview)
        scroll.pack(fill="x")
        self.listbox.configure(xscrollcommand=scroll.set)

        panel = ttk.Frame(panes)
        panes.add(panel, weight=4)
        settings = ttk.Frame(panes, padding=8)
        panes.add(settings, weight=0)
        self.widget(ttk.Label, settings, "设置", font=("Segoe UI", 11, "bold")).pack(anchor="w")

        def section(title):
            frame = self.widget(ttk.Labelframe, settings, title, padding=8)
            frame.pack(fill="x", pady=5)
            frame.columnconfigure(1, weight=1)
            return frame

        def label(frame, row, title):
            self.widget(ttk.Label, frame, title, wraplength=150, justify="right").grid(
                row=row, column=0, sticky="e", padx=(0, 7), pady=3)

        def combo(frame, row, title, variable, values, readonly=True, localized=False):
            label(frame, row, title)
            display = tk.StringVar() if localized else variable
            widget = ttk.Combobox(frame, textvariable=display, values=values, width=23,
                                  state="readonly" if readonly else "normal")
            widget.grid(row=row, column=1, sticky="ew", pady=3)
            if localized:
                def refresh():
                    widget.configure(values=[self.choice_text(value) for value in values])
                    display.set(self.choice_text(variable.get()))

                variable.trace_add("write", lambda *_: refresh())
                widget.bind("<<ComboboxSelected>>",
                            lambda _event: variable.set(values[widget.current()]))
                self.localized.append(refresh)
                refresh()
            return widget

        data = section("输出文件")
        self.formats = tuple(DATA_EXTENSIONS)
        self.format = tk.StringVar(value=self.formats[0])
        combo(data, 0, "框架", self.format, self.formats)
        self.data_file = tk.StringVar()
        self.texture_file = tk.StringVar()
        for row, title, variable, is_data in [
            (1, "数据文件", self.data_file, True), (2, "纹理文件", self.texture_file, False),
        ]:
            label(data, row, title)
            ttk.Entry(data, textvariable=variable, width=20).grid(row=row, column=1, sticky="ew")
            ttk.Button(data, text="…", width=3, command=lambda flag=is_data: self.choose_output(flag)).grid(
                row=row, column=2, padx=(3, 0))
        label(data, 3, "内容保护")
        ttk.Button(data, text="🔒", width=3, state="disabled").grid(row=3, column=1, sticky="w")

        image_settings = section("图片格式")
        self.texture_format = tk.StringVar(value="PNG-32")
        self.pixel_format = tk.StringVar(value="RGBA8888")
        texture_choices = tuple(TEXTURE_FORMATS)
        combo(image_settings, 0, "纹理格式", self.texture_format, texture_choices, localized=True)
        combo(image_settings, 1, "像素格式", self.pixel_format, tuple(PIXEL_FORMATS))
        label(image_settings, 2, "缩放变体")
        variant_row = ttk.Frame(image_settings)
        variant_row.grid(row=2, column=1, sticky="w")
        ttk.Button(variant_row, text="⚙", width=3, command=self.edit_variants).pack(side="left")
        self.variants = tk.StringVar()
        self.variant_rules = {}
        self.variant_summary = ttk.Label(variant_row)
        self.variant_summary.pack(side="left", padx=6)

        packing = section("打包")
        self.algorithm = tk.StringVar(value="MaxRects")
        self.trim_mode = tk.StringVar(value="修剪")
        self.multipack = tk.StringVar(value="Off")
        self.max_size = tk.StringVar(value="2048")
        combo(packing, 0, "算法", self.algorithm, ("基本", "网格/条带", "MaxRects", "Polygon"),
              localized=True)
        size_widget = combo(packing, 1, "最大尺寸", self.max_size, (512, 1024, 2048, 4096), False)
        size_widget.bind("<<ComboboxSelected>>", self.set_max_size)
        size_widget.bind("<Return>", self.set_max_size)
        size_widget.bind("<FocusOut>", self.set_max_size)
        combo(packing, 2, "修剪模式", self.trim_mode, ("无", "修剪", "裁剪"), localized=True)
        combo(packing, 3, "多文件打包", self.multipack, ("Off", "自动"), localized=True)
        self.numbers = {key: tk.StringVar(value=str(value)) for key, value in
                        [("width", 2048), ("height", 2048), ("padding", 2), ("extrude", 1)]}
        label(packing, 4, "挤出")
        ttk.Spinbox(packing, from_=0, to=2147483647, textvariable=self.numbers["extrude"],
                    width=6).grid(row=4, column=1, sticky="w", pady=3)
        self.flags = {"rotate": tk.BooleanVar(value=False), "pot": tk.BooleanVar(value=False)}
        label(packing, 5, "精灵间隔")
        ttk.Combobox(packing, textvariable=self.numbers["padding"], values=tuple(range(1, 11)),
                     state="readonly", width=6).grid(row=5, column=1, sticky="w", pady=3)
        self.rotate_checkbox = self.widget(ttk.Checkbutton, packing, "允许精灵旋转", variable=self.flags["rotate"])
        self.rotate_checkbox.grid(row=6, column=1, sticky="w", pady=3)
        advanced = self.widget(ttk.Labelframe, settings, "高级设置", padding=8)
        for row, (title, key) in enumerate([("最大宽度", "width"), ("最大高度", "height")]):
            label(advanced, row, title)
            entry = ttk.Entry(advanced, width=8, textvariable=self.numbers[key])
            entry.grid(row=row, column=1, sticky="w")
            if key in ("width", "height"):
                entry.bind("<FocusOut>", self.sync_max_size)
        self.widget(ttk.Checkbutton, advanced, "2 的幂尺寸", variable=self.flags["pot"]).grid(
            row=2, column=0, columnspan=2, sticky="w")

        def toggle_advanced():
            if advanced.winfo_manager():
                advanced.pack_forget()
            else:
                advanced.pack(fill="x", pady=4)

            update_advanced_button()

        def update_advanced_button():
            arrow = "<<" if advanced.winfo_manager() else ">>"
            advanced_button.configure(text=f"{self.tr('高级设置')} {arrow}")

        advanced_button = ttk.Button(settings, command=toggle_advanced)
        self.localized.append(update_advanced_button)
        update_advanced_button()
        advanced_button.pack(anchor="e", pady=4)
        self.zoom = None
        preview = ttk.Frame(panel)
        preview.pack(fill="both", expand=True)
        self.canvas = tk.Canvas(preview, bg="#242830", highlightthickness=0)
        self.canvas.grid(row=0, column=0, sticky="nsew")
        preview.rowconfigure(0, weight=1)
        preview.columnconfigure(0, weight=1)
        for orientation, command, row, column in [
            ("horizontal", self.canvas.xview, 1, 0), ("vertical", self.canvas.yview, 0, 1),
        ]:
            scrollbar = ttk.Scrollbar(preview, orient=orientation, command=command)
            scrollbar.grid(row=row, column=column, sticky="ew" if row else "ns")
            self.canvas.configure({("x" if row else "y") + "scrollcommand": scrollbar.set})
        self.canvas.bind("<Configure>", self.draw)
        navigation = ttk.Frame(panel)
        navigation.pack(fill="x", pady=4)
        self.widget(ttk.Button, navigation, "上一页", command=lambda: self.turn(-1)).pack(side="left")
        self.widget(ttk.Button, navigation, "下一页", command=lambda: self.turn(1)).pack(side="left")
        self.page_label = ttk.Label(navigation)
        self.page_label.pack(side="left", padx=10)
        self.variant_picker = ttk.Combobox(navigation, state="readonly", width=14)
        self.variant_picker.pack(side="left")
        self.variant_picker.bind("<<ComboboxSelected>>", self.select_variant)
        self.widget(ttk.Button, navigation, "适合窗口", command=lambda: self.set_zoom(None)).pack(side="right")
        ttk.Button(navigation, text="1:1", command=lambda: self.set_zoom(1)).pack(side="right")
        self.status = tk.StringVar()
        self.set_status("添加图片或文件夹后生成预览。")
        ttk.Label(root, textvariable=self.status, padding=8).pack(fill="x")

        self.fit_toolbar()
        self.update_variant_summary()
        self.variants.trace_add("write", self.update_variant_summary)
        for variable in (self.algorithm, self.format):
            variable.trace_add("write", self.update_rotation_control)
        self.update_rotation_control()
        for variable in [*self.numbers.values(), *self.flags.values(), self.format, self.variants,
                         self.texture_format, self.pixel_format, self.algorithm, self.trim_mode,
                         self.multipack]:
            variable.trace_add("write", self.queue_preview)

        if sys.platform == "win32":
            from windows_drop import enable_file_drops

            self.drop_handler = enable_file_drops(root, self.add)

    def tr(self, key, **values):
        return translate(self.language, key, **values)

    def localize(self, key, setter):
        def refresh():
            setter(self.tr(key))

        self.localized.append(refresh)
        refresh()

    def widget(self, widget_type, parent, key, **options):
        widget = widget_type(parent, **options)
        self.localize(key, lambda text: widget.configure(text=text))
        return widget

    def set_title(self):
        self.root.title(f"{self.name} · {self.tr('纹理图集打包')}")

    def change_language(self):
        self.language = self.language_choice.get()
        self.set_title()
        for refresh in self.localized:
            refresh()
        self.update_variant_summary()
        self.update_status()
        self.fit_toolbar()

    def fit_toolbar(self):
        self.root.update_idletasks()
        width = max(1067, self.toolbar.winfo_reqwidth())
        self.root.minsize(width, 680)

    def choice_text(self, value):
        if value in ("基本", "网格/条带", "无", "修剪", "裁剪", "Off", "自动"):
            return self.tr(value)
        label = self.tr(value) if "（" in value and value in TEXTURE_FORMATS else value
        if value == "Polygon" or (value in TEXTURE_FORMATS and not TEXTURE_FORMATS[value]):
            if self.language == "zh-CN":
                return f"{label}（未支持）"
            return f"{label} ({self.tr('未支持')})"
        return label

    def set_status(self, key, **values):
        self.status_message = key, values
        self.update_status()

    def update_status(self):
        key, values = self.status_message
        values = {name: error_message(self.language, value).partition(chr(10))[0]
                  if isinstance(value, Exception) else value
                  for name, value in values.items()}
        self.status.set(self.tr(key, **values))

    def update_rotation_control(self, *_):
        enabled = (self.algorithm.get() == "MaxRects"
                   and self.format.get() not in ("Unity", "LayaAir2.0", "Godot"))
        self.rotate_checkbox.state(["!disabled" if enabled else "disabled"])

    def sync_max_size(self, _event=None):
        width, height = (self.numbers[key].get() for key in ("width", "height"))
        self.max_size.set(width if width == height else f"{width} × {height}")

    def set_max_size(self, _event=None):
        value = self.max_size.get().strip()
        if value.isdecimal() and (self.numbers["width"].get() != value
                                  or self.numbers["height"].get() != value):
            for key in ("width", "height"):
                self.numbers[key].set(value)

    def choose_output(self, is_data):
        texture = self.texture_format.get()
        codec = TEXTURE_FORMATS.get(texture)
        if not is_data and codec is None:
            messagebox.showerror(self.tr("纹理格式"), self.tr("当前纹理格式需要专用编码器。"))
            return
        ext = DATA_EXTENSIONS[self.format.get()] if is_data else codec[0]
        variable = self.data_file if is_data else self.texture_file
        selected = filedialog.asksaveasfilename(
            title=self.tr("选择数据文件" if is_data else "选择纹理文件"),
            defaultextension=f".{ext}", filetypes=[(ext.upper(), f"*.{ext}")],
            initialfile=Path(variable.get()).name if variable.get() else f"atlas.{ext}")
        if selected:
            variable.set(selected)
            if is_data and codec is not None:
                self.texture_file.set(str(Path(selected).with_suffix(f".{codec[0]}")))

    def update_variant_summary(self, *_):
        count = len(parse_variants(self.variants.get()))
        self.variant_summary.configure(text=self.tr("{count} 个变体", count=count)
                                       if self.variants.get() else self.tr("原尺寸"))

    def edit_variants(self):
        tr = self.tr
        dialog = tk.Toplevel(self.root)
        dialog.title(tr("缩放变体"))
        dialog.transient(self.root)
        dialog.resizable(False, False)
        body = ttk.Frame(dialog, padding=12)
        body.pack(fill="both", expand=True)
        ttk.Label(body, text=tr("缩放变体"), font=("Segoe UI", 14, "bold")).pack(anchor="w")
        presets = ttk.Frame(body)
        presets.pack(fill="x", pady=8)
        ttk.Label(presets, text=tr("预设")).pack(side="left")
        preset_values = {tr("没有缩放变体"): [(1, "")],
                         "1× / 0.5×": [(1, ""), (0.5, "@half")],
                         "1× / 2×": [(1, ""), (2, "@2x")],
                         "1× / 2× / 3×": [(1, ""), (2, "@2x"), (3, "@3x")]}
        preset = ttk.Combobox(presets, values=list(preset_values), state="readonly", width=24)
        preset.pack(side="left", padx=6)
        preset.current(0)
        ttk.Button(presets, text=tr("应用预设"), command=lambda: apply_preset()).pack(side="left")

        list_area = ttk.Frame(body)
        list_area.pack(fill="both", expand=True)
        canvas = tk.Canvas(list_area, width=610, height=320, highlightthickness=0)
        canvas.pack(side="left", fill="both", expand=True)
        scroll = ttk.Scrollbar(list_area, orient="vertical", command=canvas.yview)
        scroll.pack(side="right", fill="y")
        canvas.configure(yscrollcommand=scroll.set)
        rows = ttk.Frame(canvas)
        canvas.create_window(0, 0, window=rows, anchor="nw")
        rows.bind("<Configure>", lambda _event: canvas.configure(scrollregion=canvas.bbox("all")))
        entries = []

        def move(frame, step):
            index = next(i for i, entry in enumerate(entries) if entry[0] is frame)
            other = index + step
            if 0 <= other < len(entries):
                entries[index], entries[other] = entries[other], entries[index]
                for row, (item, _) in enumerate(entries):
                    item.grid_configure(row=row)

        def remove(frame):
            entries[:] = [entry for entry in entries if entry[0] is not frame]
            frame.destroy()
            for row, (item, _) in enumerate(entries):
                item.grid_configure(row=row)

        def add(scale="", suffix="", rule=None):
            rule = rule or {}
            frame = ttk.Frame(rows, padding=6)
            frame.grid(row=len(entries), column=0, sticky="ew")
            fields = {}
            for row, (title, key, value) in enumerate([
                (tr("变体名称"), "suffix", suffix), (tr("缩放"), "scale", scale),
                (tr("精灵过滤器"), "filter", rule.get("filter", "")),
                (tr("最大纹理大小"), "width", rule.get("width") or ""),
            ]):
                ttk.Label(frame, text=title).grid(row=row, column=0, sticky="e", padx=4, pady=2)
                field = ttk.Entry(frame, width=28 if key != "width" else 9)
                field.grid(row=row, column=1, sticky="w", columnspan=3 if key != "width" else 1)
                field.insert(0, value)
                fields[key] = field
            ttk.Label(frame, text="×").grid(row=3, column=2)
            fields["height"] = ttk.Entry(frame, width=9)
            fields["height"].grid(row=3, column=3, sticky="w")
            fields["height"].insert(0, rule.get("height") or "")
            for row, (text, action) in enumerate([
                (tr("上移"), lambda: move(frame, -1)), (tr("下移"), lambda: move(frame, 1)),
                (tr("删除"), lambda: remove(frame)),
            ]):
                ttk.Button(frame, text=text, command=action).grid(row=row, column=4, padx=8)
            entries.append((frame, fields))

        def apply_preset():
            for frame, _ in entries:
                frame.destroy()
            entries.clear()
            for scale, suffix in preset_values[preset.get()]:
                add(scale, suffix)

        def apply():
            specs, rules = [], {}
            try:
                for _, fields in entries:
                    values = {key: field.get().strip() for key, field in fields.items()}
                    factor, suffix = values["scale"], values["suffix"]
                    if any(char in factor + suffix for char in ",:"):
                        raise LocalizedError('倍率和变体名称不能含逗号或冒号。')
                    specs.append(f"{factor}:{suffix}")
                    rule = {"filter": values["filter"]}
                    for key in ("width", "height"):
                        if values[key]:
                            rule[key] = int(values[key])
                            if rule[key] < 1:
                                raise LocalizedError('最大纹理尺寸必须是正整数。')
                    rules[suffix] = rule
                value = ",".join(specs)
                parse_variants(value)
            except ValueError as error:
                messagebox.showerror(tr("缩放变体"), error_message(self.language, error), parent=dialog)
                return
            self.variant_rules = rules
            self.variants.set(value)
            dialog.destroy()

        for scale, suffix in parse_variants(self.variants.get()):
            add(str(scale), suffix, self.variant_rules.get(suffix))
        toolbar = ttk.Frame(body)
        toolbar.pack(fill="x", pady=6)
        ttk.Button(toolbar, text=tr("添加"), command=lambda: add()).pack(side="left")
        ttk.Button(toolbar, text=tr("关闭"), command=dialog.destroy).pack(side="right")
        ttk.Button(toolbar, text=tr("应用"), command=apply).pack(side="right", padx=6)
        ttk.Label(body, text=tr("过滤器按精灵路径匹配，可用逗号分隔。尺寸留空时使用主面板设置。"), wraplength=610).pack(anchor="w")
        ttk.Checkbutton(body, text=tr("强制相同的布局（未支持）"), state="disabled").pack(anchor="w")
        dialog.bind("<Escape>", lambda _event: dialog.destroy())
        dialog.grab_set()

    def queue_preview(self, *_):
        if self.preview_job is not None:
            self.root.after_cancel(self.preview_job)
        self.preview_job = self.root.after(350, self.refresh_preview)

    def refresh_preview(self):
        self.preview_job = None
        if self.busy:
            self.queue_preview()
        elif self.paths:
            self.submit(None, automatic=True)
        else:
            self.clear_preview()

    def set_zoom(self, zoom):
        self.zoom = zoom
        self.draw()
        self.canvas.xview_moveto(0)
        self.canvas.yview_moveto(0)

    def read_options(self):
        try:
            numbers = {key: int(var.get()) for key, var in self.numbers.items()}
        except ValueError:
            raise LocalizedError('尺寸、间距和边缘扩展必须为整数。') from None
        parse_variants(self.variants.get())
        return Options(**numbers,
                       **{key: var.get() for key, var in self.flags.items()},
                       framework=self.format.get(),
                       variants=self.variants.get(),
                       texture_format=self.texture_format.get(),
                       pixel_format=self.pixel_format.get(),
                       algorithm=self.algorithm.get(),
                       trim=self.trim_mode.get() != "无", crop=self.trim_mode.get() == "裁剪",
                       multipack=self.multipack.get() == "自动",
                       variant_rules=self.variant_rules)

    def open_project(self):
        if self.busy:
            return
        filename = filedialog.askopenfilename(title=self.tr("打开项目"), filetypes=[(self.tr("TextPacker 项目"), "*.tpack")])
        if not filename:
            return
        try:
            path = Path(filename)
            project = json.loads(path.read_text(encoding="utf-8-sig"))
            options = Options(**project["options"])
            parse_variants(options.variants)
            paths = [(path.parent / value).resolve() for value in project["inputs"]]
        except (ValueError, OSError, KeyError, TypeError) as error:
            messagebox.showerror(self.tr("无法打开项目"), error_message(self.language, error))
            return
        self.clear()
        self.add(paths)
        for key, var in (self.numbers | self.flags).items():
            var.set(getattr(options, key))
        self.format.set(options.data_format)
        self.variant_rules = options.variant_rules or {}
        self.variants.set(options.variants)
        self.texture_format.set(options.texture_format)
        self.pixel_format.set(options.pixel_format)
        self.algorithm.set(options.algorithm)
        self.trim_mode.set("裁剪" if options.crop else "修剪" if options.trim else "无")
        self.multipack.set("自动" if options.multipack else "Off")
        self.sync_max_size()
        self.texture_file.set(project.get("texture_file", ""))
        self.data_file.set(project.get("data_file", ""))

    def save_project(self):
        if self.busy:
            return
        try:
            options = self.read_options()
            filename = filedialog.asksaveasfilename(title=self.tr("保存项目"), defaultextension=".tpack",
                                                     filetypes=[(self.tr("TextPacker 项目"), "*.tpack")])
            if filename:
                project = {"inputs": [str(path.resolve()) for path in self.paths],
                           "options": asdict(options), "texture_file": self.texture_file.get(),
                           "data_file": self.data_file.get()}
                Path(filename).write_text(json.dumps(project, ensure_ascii=False, indent=2),
                                          encoding="utf-8")
                self.set_status("项目已保存到 {filename}", filename=filename)
        except (ValueError, OSError) as error:
            messagebox.showerror(self.tr("无法保存项目"), error_message(self.language, error))

    def add_images(self):
        pattern = " ".join(f"*{extension}" for extension in sorted(EXTENSIONS))
        self.add(filedialog.askopenfilenames(
            title=self.tr("添加图片"),
            filetypes=[(self.tr("图片"), pattern), (self.tr("所有文件"), "*")]))

    def add_folder(self):
        folder = filedialog.askdirectory(title=self.tr("添加文件夹"))
        if folder:
            self.add([folder])

    def add(self, paths):
        for path in map(Path, paths):
            if path not in self.paths:
                self.paths.append(path)
                self.listbox.insert("end", str(path))
        self.queue_preview()

    def remove(self):
        for index in reversed(self.listbox.curselection()):
            self.paths.pop(index)
            self.listbox.delete(index)
        self.queue_preview()

    def clear(self):
        self.paths.clear()
        self.listbox.delete(0, "end")
        self.clear_preview()

    def clear_preview(self):
        self.groups = []
        self.variant_picker.configure(values=())
        self.variant_picker.set("")
        self.pages = []
        self.atlas = None
        self.draw()

    def build(self):
        self.submit(None)

    def save(self):
        if self.busy:
            return
        if not self.texture_file.get().strip() and not self.data_file.get().strip():
            self.choose_output(False)
        texture = self.texture_file.get().strip()
        data = self.data_file.get().strip()
        if texture or data:
            self.submit(Path(texture or data), data_output=Path(data) if data else None)

    def split(self):
        if self.busy:
            return
        files = filedialog.askopenfilenames(
            title=self.tr("选择图集数据文件（可多选）"),
            filetypes=[(self.tr("图集数据"), "*.plist *.json *.atlas *.tpsheet")])
        if not files:
            return
        folder = filedialog.askdirectory(title=self.tr("选择拆分输出目录"))
        if not folder:
            return
        destination = Path(folder)

        def finished(count):
            key = "已拆分 {count} 张图片到 {destination}"
            self.set_status(key, count=count, destination=destination)
            messagebox.showinfo(self.tr("拆分完成"),
                                self.tr(key, count=count, destination=destination), parent=self.root)

        self.run_task(lambda: unpack(tuple(map(Path, files)), destination), finished)

    def submit(self, output, automatic=False, data_output=None):
        if self.preview_job is not None:
            self.root.after_cancel(self.preview_job)
            self.preview_job = None
        try:
            options = self.read_options()
        except ValueError as exc:
            self.set_status("参数错误：{detail}", detail=exc)
            if not automatic:
                messagebox.showerror(self.tr("参数错误"), error_message(self.language, exc))
            return
        paths = tuple(self.paths)

        def work():
            sources = collect(paths)
            groups = pack_variants(sources, options)
            files = []
            if output is not None:
                texture_base = output.with_suffix("") if output.suffix else output
                data_base = (data_output.with_suffix("") if data_output and data_output.suffix
                             else data_output)
                files = export_variants(groups, options, texture_base, sources, data_base)
            return groups, files

        def finished(result):
            selected = self.variant_picker.get()
            self.groups, files = result
            self.options = options
            labels = [f"{scale:g}× {suffix}".rstrip() for scale, suffix, _ in self.groups]
            self.variant_picker.configure(values=labels)
            self.variant_picker.current(labels.index(selected) if selected in labels else 0)
            self.select_variant()
            if files:
                directories = "\n".join(str(directory) for directory in dict.fromkeys(
                    path.parent for path in files))
                self.set_status("已导出 {count} 个文件到 {destination}",
                                count=len(files), destination=files[0].parent)
                messagebox.showinfo(self.tr("发布成功"), self.tr("已生成文件：{count}", count=len(files)) + f"\n\n{directories}",
                                    parent=self.root)
            else:
                self.set_status("已生成 {variants} 个变体，共 {pages} 页。", variants=len(self.groups),
                                pages=sum(len(pages) for _, _, pages in self.groups))

        self.run_task(work, finished, automatic=automatic)

    def run_task(self, work, finished, automatic=False):
        self.busy = True
        for button in self.buttons:
            button.state(["disabled"])
        self.set_status("正在处理图片…")
        future = self.worker.submit(work)

        def poll():
            if not future.done():
                self.root.after(80, poll)
                return
            self.busy = False
            for button in self.buttons:
                button.state(["!disabled"])
            try:
                finished(future.result())
            except Exception as error:
                self.set_status("处理失败：{detail}", detail=error)
                if not automatic:
                    messagebox.showerror(self.tr("处理失败"), error_message(self.language, error))

        self.root.after(80, poll)

    def select_variant(self, _event=None):
        selected = self.variant_picker.current()
        if selected >= 0:
            self.scale, _, self.pages = self.groups[selected]
            self.index = 0
            self.render_page()

    def turn(self, step):
        index = self.index + step
        if 0 <= index < len(self.pages):
            self.index = index
            self.render_page()

    def render_page(self):
        self.atlas, _ = render(self.pages[self.index], self.options, "", self.scale)
        self.draw()

    def draw(self, _event=None):
        self.canvas.delete("all")
        atlas = getattr(self, "atlas", None)
        if atlas is None:
            self.photo = None
            self.page_label.configure(text="")
            return
        width, height = self.canvas.winfo_width(), self.canvas.winfo_height()
        if self.zoom is None:
            scale = min(1, max(1, width - 20) / atlas.width, max(1, height - 20) / atlas.height)
            preview = atlas.resize((max(1, int(atlas.width * scale)), max(1, int(atlas.height * scale))))
        else:
            preview = atlas
        background = Image.new("RGBA", preview.size, "#68707b")
        background.alpha_composite(preview.convert("RGBA"))
        self.photo = ImageTk.PhotoImage(background)
        region_width = max(width, preview.width + 20)
        region_height = max(height, preview.height + 20)
        self.canvas.configure(scrollregion=(0, 0, region_width, region_height))
        self.canvas.create_image(region_width // 2, region_height // 2, image=self.photo)
        self.page_label.configure(text=f"{self.index + 1} / {len(self.pages)}   "
                                       f"{atlas.width} × {atlas.height} px")


def run(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--name", default="TextPacker", help="Application name in the window title")
    args = parser.parse_args(argv)

    root = tk.Tk()
    window = Window(root, args.name)
    try:
        root.mainloop()
    finally:
        window.worker.shutdown(wait=False, cancel_futures=True)


if __name__ == "__main__":
    run()

