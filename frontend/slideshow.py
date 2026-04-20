import math
import tkinter as tk
from PIL import Image, ImageFilter, ImageTk


class SlideshowWindow(tk.Toplevel):
    def __init__(self, master, images: list[dict], interval_ms: int, on_close):
        super().__init__(master)
        self._images = images
        self._interval = interval_ms
        self._on_close = on_close
        self._idx = 0
        self._after_id = None
        self._tk_img = None

        self.configure(bg="black")
        self.attributes("-fullscreen", True)
        self.bind("<Escape>", self._exit)
        self.bind("<Right>", lambda e: self._jump(1))
        self.bind("<Left>", lambda e: self._jump(-1))
        self.bind("<space>", self._toggle_pause)
        self.focus_set()
        self._paused = False

        self._canvas = tk.Canvas(self, bg="black", highlightthickness=0)
        self._canvas.pack(expand=True, fill="both")

        self._show()

    def _show(self):
        entry = self._images[self._idx]
        sw = self.winfo_screenwidth()
        sh = self.winfo_screenheight()
        self._canvas.delete("all")

        pil_img: Image.Image | None = entry.get("pil_image")
        if pil_img:
            img = pil_img.copy()
            iw, ih = img.size
            scale = min(sw / iw, sh / ih)
            img = img.resize((max(1, int(iw * scale)), max(1, int(ih * scale))), Image.LANCZOS)
            if scale >= 2:
                img = img.filter(ImageFilter.GaussianBlur(radius=math.log2(scale) * 0.5))
            self._tk_img = ImageTk.PhotoImage(img)
            self._canvas.create_image(sw // 2, sh // 2, anchor="center", image=self._tk_img)
        else:
            self._canvas.create_text(sw // 2, sh // 2, text="Image unavailable",
                                     fill="white", font=("Arial", 20))

        title = entry.get("title", "")
        author = entry.get("author", "")
        counter = f"{self._idx + 1} / {len(self._images)}"
        pause_hint = "  [PAUSED]" if self._paused else ""
        info = f"{title}  —  {author}  [{counter}]{pause_hint}"

        # semi-transparent info bar via rectangle + text
        self._canvas.create_rectangle(0, sh - 52, sw, sh, fill="black", stipple="gray50", outline="")
        self._canvas.create_text(sw // 2, sh - 18, text=info,
                                 fill="white", font=("Arial", 13), anchor="s")
        self._canvas.create_text(sw - 12, sh - 8, text="← → navigate  |  Space pause  |  ESC exit",
                                 fill="#666666", font=("Arial", 11), anchor="se")

        if not self._paused:
            self._after_id = self.after(self._interval, self._auto_next)

    def _auto_next(self):
        self._idx = (self._idx + 1) % len(self._images)
        self._show()

    def _jump(self, delta: int):
        if self._after_id:
            self.after_cancel(self._after_id)
        self._idx = (self._idx + delta) % len(self._images)
        self._show()

    def _toggle_pause(self, _event=None):
        self._paused = not self._paused
        if self._paused:
            if self._after_id:
                self.after_cancel(self._after_id)
        self._show()

    def _exit(self, _event=None):
        if self._after_id:
            self.after_cancel(self._after_id)
        self.destroy()
        self._on_close()
