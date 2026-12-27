# OpenSeeFace for big3d2d

Security review branch · 27 December 2026 · [upstream base 50c09741](https://github.com/emilianavt/OpenSeeFace/tree/50c09741897010faad721a218b2bbe14ecad6251)

## Local CPU tracking

Use Python 3.12 and a trusted uv installation. Run these commands from the branch root. The benchmark uses the reviewed bundled fixture and opens no camera.

```sh
uv sync --frozen --no-dev --no-install-project --no-build
uv run --no-sync python test_game_security.py
uv run --no-sync python facetracker.py --benchmark 1
uv run --no-sync python facetracker.py --allow-camera -c 0 -p 11573
```

Start the last command only after permission for this session. Stop with Ctrl+C. A single face is sent to 127.0.0.1. Bind your receiver to loopback, validate packet fields and use a private worker account. Loopback UDP has no peer authentication. Other local processes may read or inject packets. No recording, custom model directories, console tracking output or remote targets are supported by this game CLI. The upstream wire format still contains sensitive facial landmarks.

This branch uses OpenCV camera capture. The game CLI bypasses the bundled DLL loaders and removes Pillow from the tracking environment. Do not ship the old Windows executable, DLLs, legacy capture modules or Unity demos. The CPU inference paths check the exact ONNX and prior-box bytes before parsing. The Windows launcher requires an existing virtual environment and prompts for camera access. Live device and Windows testing remain outstanding.
