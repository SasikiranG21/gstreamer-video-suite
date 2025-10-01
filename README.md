# GStreamer Video Suite

A monorepo for real-time video streaming and transcoding using GStreamer.

Components:
- streaming-react: React web UI for live playback over HLS/DASH.
- native: C-based GStreamer utility for live pipeline and segment generation (HLS/DASH).
- transcoder-pyqt: PyQt5 desktop app for on-demand video conversion using GStreamer plugins.

Directory layout:
- streaming-react/: React app that plays HLS/DASH streams (e.g., http://localhost:8080/hls/stream.m3u8)
- native/: C GStreamer pipeline scaffolding that can output HLS segments via hlssink2 (or DASH via dashsink)
- transcoder-pyqt/: Desktop transcoder UI with GStreamer
- media/hls/: Default output folder for HLS segments (created)
- docs/: Documentation and notes

Prerequisites (typical):
- GStreamer 1.x (base, good, bad, ugly as needed)
- pkg-config, CMake, a C compiler (clang or gcc)
- Node.js 18+ (for React app)
- Python 3.9+ (for PyQt5 app)

Quick start
1) Build and run native (HLS example)
   - Ensure hlssink2 plugin is installed (gstreamer bad plugins).
   - Example build:
     mkdir -p native/build
     cd native/build
     cmake ..
     cmake --build .
     ./gst_native
   - By default, the example pipeline in main.c demonstrates how to set up HLS via hlssink2. Adjust to your inputs (camera/file) as needed and ensure media/hls exists.

2) Serve HLS to the React app
   - Use any static file server to serve the media/hls directory at http://localhost:8080/hls.
     Example: npx http-server -p 8080 -c-1 . (from project root)
     Then open the React app; it will try http://localhost:8080/hls/stream.m3u8 by default.

3) Run streaming-react
   cd streaming-react
   npm install
   npm run dev

4) Run transcoder-pyqt
   cd transcoder-pyqt
   python3 -m venv .venv
   source .venv/bin/activate    # Windows: .venv\\Scripts\\activate
   pip install -r requirements.txt
   python app.py

Notes
- This repository provides scaffolding and example code. Integrate real sources (RTSP camera, file) and tune encoder/muxer settings for production.
- For DASH, look into dashsink or fragmenting with mp4mux and separate packagers.
# gstreamer-video-suite
