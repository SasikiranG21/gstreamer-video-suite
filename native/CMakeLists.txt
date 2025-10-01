cmake_minimum_required(VERSION 3.15)
project(gst_native_streamer C)

set(CMAKE_C_STANDARD 11)

find_package(PkgConfig REQUIRED)
pkg_check_modules(GST REQUIRED gstreamer-1.0 gstreamer-app-1.0 gstreamer-video-1.0 gstreamer-pbutils-1.0)

add_executable(gst_native src/main.c)

target_include_directories(gst_native PRIVATE ${GST_INCLUDE_DIRS})
target_link_directories(gst_native PRIVATE ${GST_LIBRARY_DIRS})
target_link_libraries(gst_native PRIVATE ${GST_LIBRARIES})
add_definitions(${GST_CFLAGS_OTHER})
