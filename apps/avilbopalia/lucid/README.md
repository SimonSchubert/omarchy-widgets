# Lucid

An offline photo studio for the phone: 4× AI upscaling, background removal,
blur, portrait enhance and old-photo restore. No account, no ads, no upload,
no limit — every pixel is worked on by this phone's own CPU.

The app is the studio; the work is done by `lucid.py`, which rides inside
`app.owl` (see [The engine](#the-engine)) and is installed on first start.

## What it does

| Mode | What it does | Needs |
| --- | --- | --- |
| AI 4× / AI 2× | Real-ESRGAN rebuilds detail, in tiles | an upscaler model |
| Fast 2× / Fast 4× | Lanczos resize with edge-aware sharpening | nothing but Pillow |
| Cutout | Lifts the subject onto transparency | a matte model |
| Blur | Sharp subject, soft background, from that matte | a matte model |
| Enhance | Portrait clean-up: skin tone, soft light, gentle detail | nothing but Pillow |
| Restore | Old photos: colour cast, dust, contrast | nothing but Pillow |

Results are saved to `Pictures/Lucid` (and `/sdcard/Pictures/Lucid`, so the
phone's gallery sees them) as JPG, PNG or WebP, with or without the original
EXIF/GPS, with an optional file-name suffix.

Setup installs Pillow, NumPy, ONNX Runtime and the model files once, into
`~/.local/share/lucid/venv` and `~/.local/share/lucid/models`. The fast modes
work before that; the AI modes say what they need. Settings picks which
upscaler and which cutout model to keep on the phone (10–176 MB each).

## The engine

`lucid.py` and `convert_model.py` are embedded in `app.owl` as an offline
source bundle: base64-encoded, XZ-compressed JSON mapping the two filenames to
their complete UTF-8 source. The launcher passes a command to the shell as one
argument, which Linux caps at 128 KiB; this bundle is 19 KB, so one `let` and
one run of the bootstrap carry it.

The `python3 -c` install command deliberately triggers the store's warning about
running a widget value as code. The bootstrap and the bundle are fixed literals
in this reviewed file, not server responses or user input; nothing is
downloaded to install the engine, and no root access is needed. Encoding is
packaging, not encryption — the source below is recoverable with the snippet at
the end.

The bootstrap writes the two files into `~/.local/share/lucid/` on first start,
under a lock, each through a temporary file and an atomic rename, and prints
`{"ok": true, "installed": true}`. Before writing anything it checks the
bundle's SHA-256 against the one fixed in `lucidDigest`; before trusting a file
it already finds on disk it compares that file's SHA-256 with the bundle's, so a
file that was edited or truncated is put back. Install is tied to the bundle's
digest, so a new version installs again, and a failed try (Linux still starting)
is retried after a minute. Only the two source files are written: state stays in
`~/.local/state/lucid/`, pictures in `Pictures/Lucid/`, the virtualenv and
models in `~/.local/share/lucid/`.

## Where the AI models come from

Setup downloads only the two models the current settings ask for, with `curl`
from `lucid.py`'s `MODELS` table, and each file is checked against the SHA-256
below **before** it is converted or used, and again before every job. A file
that does not match its checksum is deleted and reported, never run. A verified
file is remembered by size and modification time in
`~/.local/share/lucid/models/verified.json`, so the app's once-a-second status
read does not re-hash hundreds of megabytes.

| File in `models/` | Model | Size | SHA-256 |
| --- | --- | --- | --- |
| `real-esrgan-x4.onnx` | Real-ESRGAN x4 (fp32 after conversion) | 9.7 MB | `cecffbfafb475fb58ee8c9f1056cb8201cede0fb98e22dda2bbfe41a4cdf7f9c` |
| `real-esrgan-x4plus.onnx` | Real-ESRGAN x4plus | 33.7 MB | `249541812cd304f157c230e5019e2710c3ae91204e7f5bb292cd792b4a44cd0d` |
| `real-esrgan-x4-anime.onnx` | Real-ESRGAN x4plus anime 6B | 9.0 MB | `d1b82f791f80a05168f8a9a3b3ae36d6093772ee332f751bb98c99ae69c5d7cc` |
| `rvm-mobilenetv3.onnx` | Robust Video Matting, MobileNetV3 fp32 | 15.0 MB | `88d4531297118f595bf2fd60f6f566aec2e559393802d1f436c380f0cbbd2828` |
| `rvm-resnet50.onnx` | Robust Video Matting, ResNet50 fp32 | 107.5 MB | `25db300fcb6ee27f941a1b52c97856e8d1f13c7f35817f81a612f89af0e8a85c` |
| `u2net.onnx` | U²-Net (rembg) | 176.0 MB | `8d10d2f3bb75ae3b6d527c77944fc5e7dcd94b29809d47a739a7a728a912b491` |

Sources:

- `https://huggingface.co/Jamesb040/realesrganfp16-onnx-5mb` → `model.onnx`,
  4,887,469 bytes, SHA-256
  `ce89b494b6adad237792c31d1012d28604bb22d6cd06b8b5903713d4ed636117`. This one
  is published in half precision because GPUs like it that way; ONNX Runtime's
  CPU kernel has no fp16 math, so setup widens every weight, constant and the
  input/output types to fp32 with `convert_model.py` (the same script that is
  embedded) and checks the result against the `real-esrgan-x4.onnx` hash above.
- `https://huggingface.co/julienkay/Real-ESRGAN-onnx` → `onnx/RealESRGAN_x4plus.onnx`
  and `onnx/RealESRGAN_x4plus_anime_6B.onnx`.
- `https://github.com/PeterL1n/RobustVideoMatting/releases/tag/v1.0.0` →
  `rvm_mobilenetv3_fp32.onnx` and `rvm_resnet50_fp32.onnx` (MIT).
- `https://github.com/danielgatis/rembg/releases/tag/v0.0.0` → `u2net.onnx`
  (Apache-2.0).

Nothing else is fetched: the app makes no request while it works, and the
photos never leave the phone.

## Files and privacy

- Reads a photo through the launcher's picker (`omalauncher pick`), keeps a copy
  in `~/.local/state/lucid/work/`, and never uploads it.
- Writes results to `Pictures/Lucid/` and `/sdcard/Pictures/Lucid/`; a result
  can be deleted from the app, which removes both copies.
- "Keep metadata" is off by default: saved files carry no EXIF or GPS unless
  the switch is on.
- `omalauncher share` opens Android's share sheet for a result; the app itself
  sends nothing.

## Inspect the embedded engine without running it

Run this in this folder. It parses only the three JSON string literals and
prints the verified sources; it does **not** run the bootstrap.

```sh
python - <<'PY'
import base64, hashlib, json, lzma
from pathlib import Path
app = Path('app.owl').read_text()
def literal(name):
    line = next(line for line in app.splitlines()
                if line.startswith('  let ' + name + ' = '))
    return json.loads(line.split(' = ', 1)[1])
bundle = literal('lucidBundle')
decoder = lzma.LZMADecompressor(memlimit=64 * 1024 * 1024)
raw = decoder.decompress(base64.b64decode(bundle, validate=True),
                         max_length=2 * 1024 * 1024)
assert decoder.eof and not decoder.unused_data
expected = literal('lucidDigest')
assert hashlib.sha256(raw).hexdigest() == expected
for name, text in json.loads(raw).items():
    print(f'===== {name} =====')
    print(text)
PY
```

## License

MIT.
