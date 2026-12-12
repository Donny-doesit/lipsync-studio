# Donny.WOW — LipSync Studio

Procedural Three.js cybernetic humanoid with neon-green lighting, articulated jaw, blinking and idle animation. Microphone RMS amplitude drives jaw movement; no phoneme recognition yet. Audio stays local.

## Deploy
GitHub Settings > Pages > Deploy from a branch > main > /(root) > Save. Alternatively serve locally with `python -m http.server 8000`.

## OBS
Copy overlay URL from studio. Add Browser Source at 1280x720 or 1920x1080. Use Interact and click Enable microphone if supported. If microphone access fails, open overlay URL in Chrome/Edge with `&chroma=1`, enable microphone, capture window in OBS and apply custom magenta chroma key (#ff00ff). Capture microphone audio separately. Same-browser tabs can share animation through BroadcastChannel, but separate OBS processes generally cannot.

## Limitations
Requires WebGL, network access to pinned Three.js CDN and HTTPS or localhost. Browser and OBS end-to-end testing pending. No trained model or phoneme inference in V1.

## V3 — Windows local microphone bridge
Install Python 3.11 or 3.12, download and extract the repository ZIP, then double-click `start-bridge.bat`. Keep the console open. In Streamlabs Browser Source use `http://127.0.0.1:8766/?overlay=1&model=dragon&bridge=1`. No browser microphone permission is needed. The local HTTP page avoids HTTPS-to-insecure-WebSocket restrictions. The bridge listens only on loopback and transmits RMS levels, not audio. For alternate microphones run `start-bridge.bat --list-devices`, then `start-bridge.bat --device N`. Windows desktop microphone access must be enabled. Close the console to stop. Requires internet for first dependency install and Three.js CDN. Windows/Streamlabs end-to-end testing pending.
