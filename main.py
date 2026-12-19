from kivy.app import App
from kivy.lang import Builder
from kivy.clock import Clock
from kivy.utils import platform
from kivy.metrics import dp
from kivy.properties import StringProperty, NumericProperty, BooleanProperty
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.popup import Popup
from kivy.uix.label import Label
from urllib.parse import urlparse
import os
import threading
import requests

KV = r"""
#:import dp kivy.metrics.dp
<NeonButton@Button>:
    background_normal: ''
    background_down: ''
    background_color: (0.0, 0.65, 0.25, 1) if self.state == 'normal' else (0.0, 0.4, 0.17, 1)
    color: (0.88, 1, 0.91, 1)
    bold: True
    size_hint_y: None
    height: dp(48)
    canvas.before:
        Color:
            rgba: (0.0, 0.95, 0.35, 0.22)
        Line:
            rounded_rectangle: (self.x, self.y, self.width, self.height, dp(10))
            width: dp(1.1)

<Root>:
    orientation: 'vertical'
    padding: dp(18)
    spacing: dp(12)
    canvas.before:
        Color:
            rgba: (0.015, 0.035, 0.022, 1)
        Rectangle:
            pos: self.pos
            size: self.size
    BoxLayout:
        size_hint_y: None
        height: dp(58)
        orientation: 'vertical'
        Label:
            text: '[b][color=00ff66]CART3R[/color].MEDIA[/b]'
            markup: True
            font_size: '24sp'
            halign: 'left'
            text_size: self.size
            color: (0.85, 1, 0.9, 1)
        Label:
            text: 'MEDIA DOWNLOADER  /  DIRECT LINKS'
            font_size: '10sp'
            halign: 'left'
            text_size: self.size
            color: (0.30, 0.70, 0.43, 1)
    BoxLayout:
        size_hint_y: None
        height: dp(1)
        canvas:
            Color:
                rgba: (0, 0.85, 0.30, 0.65)
            Rectangle:
                pos: self.pos
                size: self.size
    Label:
        text: 'Paste a direct image or video file URL'
        size_hint_y: None
        height: dp(28)
        color: (0.72, 0.90, 0.77, 1)
        halign: 'left'
        text_size: self.size
    TextInput:
        id: url_input
        hint_text: 'https://example.com/media/video.mp4'
        multiline: False
        size_hint_y: None
        height: dp(52)
        padding: dp(12), dp(14)
        background_normal: ''
        background_active: ''
        background_color: (0.045, 0.085, 0.055, 1)
        foreground_color: (0.9, 1, 0.92, 1)
        cursor_color: (0, 1, 0.4, 1)
        hint_text_color: (0.35, 0.52, 0.40, 1)
    Label:
        text: 'Downloads the file as provided by its source. No watermark removal or platform restriction bypass.'
        color: (0.43, 0.68, 0.50, 1)
        font_size: '11sp'
        size_hint_y: None
        height: dp(38)
        halign: 'left'
        valign: 'middle'
        text_size: self.width, None
    NeonButton:
        text: 'DOWNLOAD MEDIA'
        on_release: root.start_download()
    BoxLayout:
        size_hint_y: None
        height: dp(34)
        Label:
            text: 'TRANSFER PROGRESS'
            color: (0.42, 0.76, 0.52, 1)
            font_size: '11sp'
            halign: 'left'
            text_size: self.size
        Label:
            text: root.progress_text
            color: (0, 1, 0.4, 1)
            font_size: '11sp'
            halign: 'right'
            text_size: self.size
    ProgressBar:
        max: 100
        value: root.progress
        size_hint_y: None
        height: dp(8)
    BoxLayout:
        size_hint_y: None
        height: dp(76)
        orientation: 'vertical'
        padding: dp(12)
        canvas.before:
            Color:
                rgba: (0.035, 0.075, 0.045, 1)
            RoundedRectangle:
                pos: self.pos
                size: self.size
                radius: [dp(10)]
        Label:
            text: root.status
            color: (0.75, 0.94, 0.80, 1)
            halign: 'left'
            valign: 'middle'
            text_size: self.size
    Widget:
        size_hint_y: 1
    Label:
        text: 'Only download media you own or are authorized to save.'
        size_hint_y: None
        height: dp(24)
        font_size: '10sp'
        color: (0.35, 0.57, 0.41, 1)
"""

class Root(BoxLayout):
    status = StringProperty("Ready. Paste a direct media-file URL to begin.")
    progress = NumericProperty(0)
    progress_text = StringProperty("0%")
    busy = BooleanProperty(False)

    def _notify(self, message):
        self.status = message

    def start_download(self):
        if self.busy:
            self.status = "A download is already running."
            return
        url = self.ids.url_input.text.strip()
        parsed = urlparse(url)
        if parsed.scheme not in ("http", "https") or not parsed.netloc:
            self.status = "Enter a valid HTTPS or HTTP direct media URL."
            return
        self.busy = True
        self.progress = 0
        self.progress_text = "0%"
        self.status = "Connecting to source…"
        threading.Thread(target=self._download_worker, args=(url,), daemon=True).start()

    def _download_worker(self, url):
        try:
            headers = {"User-Agent": "CART3R.Media/1.0"}
            with requests.get(url, stream=True, timeout=(15, 60), headers=headers,
                              allow_redirects=True) as response:
                response.raise_for_status()
                content_type = response.headers.get("Content-Type", "").split(";")[0].lower()
                allowed = content_type.startswith("image/") or content_type.startswith("video/")
                if not allowed and content_type not in ("application/octet-stream", "binary/octet-stream"):
                    raise ValueError("The URL does not appear to point to an image or video file.")
                name = os.path.basename(urlparse(response.url).path) or "download"
                name = "".join(c for c in name if c.isalnum() or c in "._-")[:100] or "download"
                if "." not in name:
                    ext = {
                        "image/jpeg": ".jpg", "image/png": ".png", "image/webp": ".webp",
                        "video/mp4": ".mp4", "video/webm": ".webm", "video/quicktime": ".mov"
                    }.get(content_type, ".bin")
                    name += ext
                out_dir = self._download_dir()
                os.makedirs(out_dir, exist_ok=True)
                target = os.path.join(out_dir, name)
                stem, ext = os.path.splitext(target)
                n = 1
                while os.path.exists(target):
                    target = f"{stem}_{n}{ext}"
                    n += 1
                total = int(response.headers.get("Content-Length", "0") or 0)
                done = 0
                with open(target, "wb") as f:
                    for chunk in response.iter_content(chunk_size=128 * 1024):
                        if not chunk:
                            continue
                        f.write(chunk)
                        done += len(chunk)
                        if total:
                            pct = min(100, int(done * 100 / total))
                            Clock.schedule_once(lambda dt, p=pct: self._set_progress(p), 0)
                Clock.schedule_once(lambda dt: self._finish(target), 0)
        except Exception as exc:
            msg = str(exc)[:180]
            Clock.schedule_once(lambda dt, m=msg: self._fail(m), 0)

    def _download_dir(self):
        if platform == "android":
            try:
                from android.storage import primary_external_storage_path
                return os.path.join(primary_external_storage_path(), "Download", "CART3R Media")
            except Exception:
                return App.get_running_app().user_data_dir
        return os.path.join(os.path.expanduser("~"), "Downloads", "CART3R Media")

    def _set_progress(self, pct):
        self.progress = pct
        self.progress_text = f"{pct}%"
        self.status = "Downloading media…"

    def _finish(self, path):
        self.busy = False
        self.progress = 100
        self.progress_text = "100%"
        self.status = f"Saved successfully:\\n{path}"

    def _fail(self, message):
        self.busy = False
        self.status = f"Download failed: {message}"

class CarterMediaApp(App):
    def build(self):
        Builder.load_string(KV)
        return Root()

if __name__ == "__main__":
    CarterMediaApp().run()
