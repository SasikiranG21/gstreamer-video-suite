import sys
from pathlib import Path

from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QPushButton, QFileDialog,
    QVBoxLayout, QLabel
)

# GStreamer via PyGObject
import gi
try:
    gi.require_version('Gst', '1.0')
    from gi.repository import Gst, GLib
    GST_AVAILABLE = True
except (ValueError, ImportError):
    GST_AVAILABLE = False

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("GStreamer Transcoder")
        self.resize(500, 200)

        self.input_path = None
        self.pipeline = None

        container = QWidget()
        layout = QVBoxLayout()

        self.status = QLabel("Select a file to transcode.")
        btn_open = QPushButton("Open File")
        btn_run = QPushButton("Convert to MP4 (x264)")

        btn_open.clicked.connect(self.choose_file)
        btn_run.clicked.connect(self.start_transcode)

        layout.addWidget(self.status)
        layout.addWidget(btn_open)
        layout.addWidget(btn_run)
        container.setLayout(layout)
        self.setCentralWidget(container)

        if GST_AVAILABLE:
            Gst.init(None)
            print("[GST] Initialized GStreamer")
        else:
            self.status.setText("GStreamer not available. Install PyGObject and gst-python.")
            print("[GST] Not available. Install PyGObject and gst-python.")

    def choose_file(self):
        path, _ = QFileDialog.getOpenFileName(self, "Select input video")
        if path:
            self.input_path = Path(path)
            self.status.setText(f"Selected: {self.input_path}")
            print(f"[UI] Selected input: {self.input_path}")

    def start_transcode(self):
        if not GST_AVAILABLE:
            self.status.setText("GStreamer not available.")
            print("[GST] Start aborted: GStreamer not available")
            return
        if not self.input_path:
            self.status.setText("Please select an input file first.")
            print("[UI] Start aborted: no input selected")
            return

        output = self.input_path.with_suffix('.mp4')
        # Simple example pipeline; tune for quality/format as needed.
        # filesrc ! decodebin ! x264enc ! mp4mux ! filesink
        pipeline_desc = (
            f"filesrc location=\"{self.input_path}\" ! decodebin ! videoconvert ! "
            f"x264enc tune=zerolatency speed-preset=veryfast bitrate=2000 ! "
            f"mp4mux faststart=true ! filesink location=\"{output}\""
        )

        self.status.setText("Starting transcode...")
        print(f"[GST] Output will be: {output}")
        print("[GST] Launching pipeline:")
        print(pipeline_desc)

        err, self.pipeline = self._launch_pipeline(pipeline_desc)
        if err:
            self.status.setText(f"Pipeline error: {err}")
            print(f"[GST] Pipeline error: {err}")
            return

        bus = self.pipeline.get_bus()
        bus.add_signal_watch()
        bus.connect("message", self.on_bus_message)
        print("[GST] Bus watch attached")

        print("[GST] Setting pipeline to PLAYING")
        self.pipeline.set_state(Gst.State.PLAYING)

    def _launch_pipeline(self, desc):
        try:
            pipeline = Gst.parse_launch(desc)
            print("[GST] Pipeline created successfully")
            return None, pipeline
        except Exception as e:
            return str(e), None

    def on_bus_message(self, bus, message):
        t = message.type
        if t == Gst.MessageType.ERROR:
            err, dbg = message.parse_error()
            self.status.setText(f"Error: {err}")
            print(f"[GST][ERROR] from {message.src.get_name()}: {err}")
            if dbg:
                print(f"[GST][ERROR][DEBUG] {dbg}")
            if self.pipeline:
                self.pipeline.set_state(Gst.State.NULL)
        elif t == Gst.MessageType.WARNING:
            err, dbg = message.parse_warning()
            print(f"[GST][WARN] from {message.src.get_name()}: {err}")
            if dbg:
                print(f"[GST][WARN][DEBUG] {dbg}")
        elif t == Gst.MessageType.STATE_CHANGED:
            if message.src == self.pipeline:
                old, new, pending = message.parse_state_changed()
                print(f"[GST] State changed: {Gst.Element.state_get_name(old)} -> {Gst.Element.state_get_name(new)} (pending: {Gst.Element.state_get_name(pending)})")
        elif t == Gst.MessageType.PROGRESS:
            # On newer GStreamer versions, this message carries human-readable progress text.
            try:
                type_, code, text = message.parse_progress()
                print(f"[GST][PROGRESS] {type_} {code}: {text}")
                self.status.setText(f"{text}")
            except Exception:
                s = message.get_structure()
                if s:
                    print(f"[GST][PROGRESS] {s.to_string()}")
        elif t == Gst.MessageType.EOS:
            self.status.setText("Done.")
            print("[GST] EOS received — transcode complete")
            if self.pipeline:
                self.pipeline.set_state(Gst.State.NULL)
        else:
            # Uncomment to log all other messages:
            # print(f\"[GST] Message: {t.value_nick}\")
            pass

if __name__ == "__main__":
    app = QApplication(sys.argv)
    w = MainWindow()
    w.show()
    sys.exit(app.exec_())