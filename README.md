# Donny.WOW — LipSync Studio

Procedural Three.js cybernetic humanoid with neon-green lighting, articulated jaw, blinking and idle animation. Microphone RMS amplitude drives jaw movement; no phoneme recognition yet. Audio stays local.

## Deploy
GitHub Settings > Pages > Deploy from a branch > main > /(root) > Save. Alternatively serve locally with `python -m http.server 8000`.

## OBS
Copy overlay URL from studio. Add Browser Source at 1280x720 or 1920x1080. Use Interact and click Enable microphone if supported. If microphone access fails, open overlay URL in Chrome/Edge with `&chroma=1`, enable microphone, capture window in OBS and apply custom magenta chroma key (#ff00ff). Capture microphone audio separately. Same-browser tabs can share animation through BroadcastChannel, but separate OBS processes generally cannot.

## Limitations
Requires WebGL, network access to pinned Three.js CDN and HTTPS or localhost. Browser and OBS end-to-end testing pending. No trained model or phoneme inference in V1.
