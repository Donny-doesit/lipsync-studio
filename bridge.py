"""Local microphone RMS bridge and static studio server."""
import asyncio, json, math, pathlib, threading, argparse, functools
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
import sounddevice as sd
from websockets.asyncio.server import serve
from websockets.exceptions import ConnectionClosed

ROOT = pathlib.Path(__file__).resolve().parent
level = 0.0

def audio(indata, frames, time_info, status):
    global level
    level = min(1.0, math.sqrt(float((indata * indata).mean())))

async def client(ws):
    if ws.request.path != "/audio":
        await ws.close(code=1008)
        return
    try:
        while True:
            await ws.send(json.dumps({"rms": level}))
            await asyncio.sleep(1/30)
    except ConnectionClosed:
        pass

async def run(device):
    handler = functools.partial(SimpleHTTPRequestHandler, directory=str(ROOT))
    http = ThreadingHTTPServer(("127.0.0.1", 8766), handler)
    threading.Thread(target=http.serve_forever, daemon=True).start()
    try:
        async with serve(client, "127.0.0.1", 8765,
                         origins=["http://127.0.0.1:8766", "http://localhost:8766"]):
            with sd.InputStream(device=device, channels=1, dtype="float32",
                                blocksize=512, callback=audio):
                print("Microphone active. Keep this window open.", flush=True)
                print("Studio: http://127.0.0.1:8766/", flush=True)
                print("Streamlabs: http://127.0.0.1:8766/?overlay=1&model=dragon&bridge=1", flush=True)
                await asyncio.Future()
    finally:
        http.shutdown()
        http.server_close()

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--device", type=int)
    parser.add_argument("--list-devices", action="store_true")
    args = parser.parse_args()
    if args.list_devices:
        print(sd.query_devices())
    else:
        try:
            asyncio.run(run(args.device))
        except KeyboardInterrupt:
            pass
