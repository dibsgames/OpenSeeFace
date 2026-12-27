"""Local tracking controls. No camera, neural runtime or native imports here."""
import hashlib
from pathlib import Path

MODELS = Path(__file__).resolve().parent / "models"
REVIEWED = {
    "benchmark.bin": [
        84833,
        "ab169ee3410eb8b8ab97d2fd76682c20edc61da670af273b1d95c398a404bf08"
    ],
    "lm_model0_opt.onnx": [
        1902521,
        "43c9c58f03701cc15b8423c49b78af348a6397334d348887e0fda59013275c29"
    ],
    "lm_model1_opt.onnx": [
        4842329,
        "5bec42b298a24142cdb249a7256d65bc3fc0fbc673fa1752a64f4d7164719c9f"
    ],
    "lm_model2_opt.onnx": [
        8494061,
        "16b33ba7d854a0643875ab3da3a620b4b650f2a7f032dd6f634f881cac108304"
    ],
    "lm_model3_opt.onnx": [
        13500226,
        "5aa0ab2594acaf2e1d3916a8de592cffeb1f1a7a7f778cad2f37948bff6549d1"
    ],
    "lm_model4_opt.onnx": [
        13501414,
        "2aae9c99a700f756e71781f114ebeac87cdf635f9275a71df80456388c29ceef"
    ],
    "lm_modelT_opt.onnx": [
        13354685,
        "b8cc2242b10ff9297cfe1b93a61c1517c79e5c89b0726b0007f91f893c8dadaa"
    ],
    "lm_modelU_opt.onnx": [
        4843555,
        "53aeb0ad17638089faac5e7969931b269eaa5be9ccf67d354776d9b301d81c7b"
    ],
    "lm_modelV_opt.onnx": [
        13501412,
        "2cf5a9f2219660c5b6319ca46d45f1c2eff6df09aabbd21727f1d96f5877952c"
    ],
    "mnv3_detection_opt.onnx": [
        568302,
        "0e8e4806766d85ab067a52c7af0dcb59eb7f9dfe580b44f20a8e6ab712d89809"
    ],
    "mnv3_gaze32_split_opt.onnx": [
        3922610,
        "1d49e9675cfda0cc26a2e7758af2105c50141753c6e538f0dbafcf651a03a6c0"
    ],
    "priorbox_640x640.json": [
        1337121,
        "cd4f52b281b509ee8e4f056cc49842c52dc35baa71e15a61b93182f0ae6d4763"
    ],
    "retinaface_640x640_opt.onnx": [
        1713525,
        "c8672bf91ca858d7b51e258ac39e41eb2a03309502ccb868e4fa1e4354dd0f89"
    ]
}


def checked_bytes(path):
    path = Path(path).absolute()
    if path.parent != MODELS or path.name not in REVIEWED:
        raise ValueError("Only bundled models are permitted")
    size, digest = REVIEWED[path.name]
    if (path.is_symlink() or MODELS.is_symlink() or not path.is_file()
            or path.resolve(strict=True) != path or path.stat().st_size != size):
        raise ValueError("Unexpected tracking asset")
    with path.open("rb") as f:
        data = f.read(size + 1)
    if len(data) != size or hashlib.sha256(data).hexdigest() != digest:
        raise ValueError("Tracking asset digest mismatch")
    return data


def check_args(args):
    if args.ip != "127.0.0.1" or not 1024 <= args.port <= 65535:
        raise ValueError("Use 127.0.0.1 and a non-privileged UDP port")
    if (args.video_out is not None or args.dump_points or args.log_data
            or args.log_output or args.model_dir is not None or args.raw_rgb):
        raise ValueError("File capture, data logs, raw input and custom models are disabled")
    if args.benchmark > 0:
        return
    if not args.allow_camera or args.capture not in {str(i) for i in range(16)}:
        raise ValueError("After consent, pass --allow-camera and a camera index from 0 to 15")
    if not (1 <= args.fps <= 60 and 1 <= args.width <= 1920
            and 1 <= args.height <= 1080 and 1 <= args.max_threads <= 8 and args.faces == 1):
        raise ValueError("Use a single face, up to 1080p, 60 FPS and 8 threads")
