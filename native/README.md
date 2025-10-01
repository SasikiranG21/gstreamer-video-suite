# native

C-based GStreamer utility to demonstrate live HLS segment generation.

Build:
mkdir -p build
cd build
cmake ..
cmake --build .

Run:
./gst_native

Notes:
- Ensure GStreamer base/good/bad plugins are installed. hlssink2 is part of the bad plugins set.
- To use a real source, replace videotestsrc with e.g. filesrc location=yourfile ! decodebin or a camera source.
- Output files go to ../../media/hls relative to build/run if you run from build. Adjust paths accordingly or run from repo root.
