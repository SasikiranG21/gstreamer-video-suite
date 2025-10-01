# transcoder-pyqt

A simple PyQt5 desktop GUI that uses GStreamer to transcode video files to MP4 (H.264).

Setup:
python3 -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
python app.py

Notes:
- Ensure system GStreamer runtimes and plugins are installed; Python bindings require PyGObject/gst-python.
- Modify the pipeline in app.py to support additional formats (e.g., VP9/AV1, audio, container changes).
