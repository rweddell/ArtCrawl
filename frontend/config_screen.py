import customtkinter as ctk


class ConfigScreen(ctk.CTkFrame):
    def __init__(self, master, config: dict, on_start):
        super().__init__(master)
        self._config = config
        self._on_start = on_start
        self._build()

    def _build(self):
        self.pack(expand=True, fill="both", padx=40, pady=30)

        ctk.CTkLabel(self, text="ArtCrawl", font=ctk.CTkFont(size=30, weight="bold")).pack(pady=(0, 4))
        ctk.CTkLabel(self, text="DeviantArt Image Slideshow", font=ctk.CTkFont(size=13)).pack(pady=(0, 22))

        ctk.CTkLabel(self, text="Search Keyword", anchor="w").pack(fill="x")
        self._keyword = ctk.CTkEntry(self, placeholder_text="e.g. digital art, landscape, portrait")
        self._keyword.insert(0, self._config["keyword"])
        self._keyword.pack(fill="x", pady=(2, 14))

        num_label = ctk.CTkLabel(self, text=f"Number of Images: {self._config['num_images']}", anchor="w")
        num_label.pack(fill="x")
        self._num_var = ctk.IntVar(value=self._config["num_images"])
        ctk.CTkSlider(
            self, from_=5, to=100, number_of_steps=19, variable=self._num_var,
            command=lambda v, l=num_label: l.configure(text=f"Number of Images: {int(v)}")
        ).pack(fill="x", pady=(2, 14))

        int_label = ctk.CTkLabel(self, text=f"Slide Interval: {self._config['interval_seconds']}s", anchor="w")
        int_label.pack(fill="x")
        self._int_var = ctk.IntVar(value=self._config["interval_seconds"])
        ctk.CTkSlider(
            self, from_=1, to=60, number_of_steps=59, variable=self._int_var,
            command=lambda v, l=int_label: l.configure(text=f"Slide Interval: {int(v)}s")
        ).pack(fill="x", pady=(2, 14))

        self._safe_var = ctk.BooleanVar(value=self._config["safe_search"])
        ctk.CTkCheckBox(self, text="Safe Search (recommended)", variable=self._safe_var).pack(anchor="w", pady=(0, 18))

        self._status = ctk.CTkLabel(self, text="", text_color="gray", wraplength=380)
        self._status.pack()

        self._start_btn = ctk.CTkButton(self, text="Start Slideshow", command=self._start, height=42)
        self._start_btn.pack(fill="x", pady=(8, 0))

    def set_status(self, msg: str, color: str = "gray"):
        self._status.configure(text=msg, text_color=color)

    def set_loading(self, loading: bool):
        self._start_btn.configure(state="disabled" if loading else "normal")

    def _start(self):
        keyword = self._keyword.get().strip()
        if not keyword:
            self.set_status("Please enter a search keyword.", "red")
            return
        self.set_status("")
        self._on_start({
            "keyword": keyword,
            "num_images": int(self._num_var.get()),
            "interval_seconds": int(self._int_var.get()),
            "safe_search": self._safe_var.get(),
        })
