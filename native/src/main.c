#include <gst/gst.h>
#include <glib.h>
#include <signal.h>
#include <stdio.h>

static GMainLoop *loop = NULL;

static void handle_sigint(int signum) {
  if (loop) {
    g_main_loop_quit(loop);
  }
}

int main(int argc, char *argv[]) {
  gst_init(&argc, &argv);

  // Example HLS pipeline using videotestsrc and hlssink2.
  // Replace videotestsrc with your actual source (e.g., v4l2src, avfvideosrc, filesrc + decodebin).
  // Ensure media/hls directory exists relative to the working directory.
  const gchar *pipeline_desc =
      "videotestsrc is-live=true pattern=smpte ! videoconvert ! x264enc tune=zerolatency bitrate=2000 speed-preset=ultrafast ! h264parse ! mpegtsmux ! hlssink2 target-duration=2 max-files=5 playlist-location=/Users/sasikiran/Documents/gstreamer-video-suite/native/media/hls/:stream.m3u8 location=media/hls/segment_%05d.ts";

  GError *error = NULL;
  GstElement *pipeline = gst_parse_launch(pipeline_desc, &error);
  if (!pipeline) {
    g_printerr("Failed to create pipeline: %s\n", error ? error->message : "unknown error");
    if (error) g_error_free(error);
    return -1;
  }

  signal(SIGINT, handle_sigint);
  signal(SIGTERM, handle_sigint);

  GstStateChangeReturn ret = gst_element_set_state(pipeline, GST_STATE_PLAYING);
  if (ret == GST_STATE_CHANGE_FAILURE) {
    g_printerr("Failed to set pipeline to PLAYING.\n");
    gst_object_unref(pipeline);
    return -1;
  }

  loop = g_main_loop_new(NULL, FALSE);
  g_print("Pipeline running. Press Ctrl+C to stop.\n");
  g_main_loop_run(loop);

  g_print("Stopping...\n");
  gst_element_set_state(pipeline, GST_STATE_NULL);
  gst_object_unref(pipeline);
  if (loop) g_main_loop_unref(loop);

  return 0;
}
