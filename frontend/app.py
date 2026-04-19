import queue
import threading

import customtkinter as ctk

from backend import config as cfg_mod
from backend import feed, image_cache
from frontend.config_screen import ConfigScreen
from frontend.slideshow import SlideshowWindow

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class App:
    def __init__(self):
        self._root = ctk.CTk()
        self._root.title("ArtCrawl")
        self._root.geometry("500x530")
        self._root.resizable(False, False)
        self._config = cfg_mod.load()
        self._screen: ConfigScreen | None = None

    def run(self):
        self._show_config()
        self._root.mainloop()

    def _show_config(self):
        if self._screen:
            self._screen.destroy()
        self._screen = ConfigScreen(self._root, self._config, self._on_start)

    def _on_start(self, new_cfg: dict):
        self._config = new_cfg
        cfg_mod.save(new_cfg)
        self._screen.set_loading(True)
        self._screen.set_status("Fetching RSS feed...", "gray")
        q: queue.Queue = queue.Queue()
        threading.Thread(target=self._fetch_worker, args=(new_cfg, q), daemon=True).start()
        self._root.after(100, lambda: self._poll(q))

    def _fetch_worker(self, cfg: dict, q: queue.Queue):
        try:
            items = feed.fetch_image_data(cfg["keyword"], cfg["num_images"])
            if not items:
                q.put(("error", "No images found. Try a different keyword."))
                return
            loaded = []
            for i, item in enumerate(items):
                q.put(("status", f"Downloading image {i + 1} / {len(items)}..."))
                loaded.append({**item, "pil_image": image_cache.get(item["url"])})
            q.put(("done", loaded))
        except Exception as e:
            q.put(("error", f"Error: {e}"))

    def _poll(self, q: queue.Queue):
        try:
            while True:
                kind, data = q.get_nowait()
                if kind == "status":
                    self._screen.set_status(data)
                elif kind == "error":
                    self._screen.set_status(data, "red")
                    self._screen.set_loading(False)
                    return
                elif kind == "done":
                    self._launch(data)
                    return
        except queue.Empty:
            pass
        self._root.after(100, lambda: self._poll(q))

    def _launch(self, images: list[dict]):
        valid = [img for img in images if img["pil_image"] is not None]
        if not valid:
            self._screen.set_status("No images could be loaded. Check your connection.", "red")
            self._screen.set_loading(False)
            return
        self._screen.set_status(f"Loaded {len(valid)} images.", "green")
        self._root.withdraw()
        SlideshowWindow(
            self._root, valid,
            self._config["interval_seconds"] * 1000,
            self._on_slideshow_close,
        )

    def _on_slideshow_close(self):
        self._root.deiconify()
        self._screen.set_loading(False)
        self._screen.set_status("Slideshow ended. Adjust settings and start again.", "gray")
