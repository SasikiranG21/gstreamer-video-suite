import React, { useEffect, useRef, useState } from 'react'
import Hls from 'hls.js'

export default function App() {
  const videoRef = useRef(null)
  const [url, setUrl] = useState(
    import.meta.env.VITE_HLS_URL || 'http://localhost:8080/hls/stream.m3u8'
  )

  useEffect(() => {
    const video = videoRef.current
    if (!video || !url) return

    if (Hls.isSupported()) {
      const hls = new Hls({
        enableWorker: true,
        lowLatencyMode: true,
      })
      hls.loadSource(url)
      hls.attachMedia(video)
      hls.on(Hls.Events.MANIFEST_PARSED, () => video.play().catch(() => {}))
      return () => hls.destroy()
    } else if (video.canPlayType('application/vnd.apple.mpegurl')) {
      video.src = url
      video.addEventListener('loadedmetadata', () => video.play().catch(() => {}))
      return () => video.removeAttribute('src')
    }
  }, [url])

  return (
    <div style={{ padding: 16, fontFamily: 'sans-serif' }}>
      <h1>GStreamer Live Player (HLS)</h1>
      <div style={{ marginBottom: 8 }}>
        <input
          style={{ width: 420 }}
          value={url}
          onChange={(e) => setUrl(e.target.value)}
          placeholder="Enter HLS URL (e.g. http://localhost:8080/hls/stream.m3u8)"
        />
      </div>
      <video ref={videoRef} controls style={{ width: 640, height: 360, background: '#000' }} />
    </div>
  )
}
