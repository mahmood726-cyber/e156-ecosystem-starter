"""Rebuild the original 600-dpi TIFF byte-for-byte from the archived PNG.
The source is the project's own provisional forest plot, not a publisher image.
Pinned Pillow 12.3.0; fail closed on input or output hash mismatch.
"""
from pathlib import Path
import argparse, hashlib, io
from PIL import Image

PNG_SHA256='f3f4d89811a5797c8e7d6675dd147727332f59d2f784139587bdb6b2184c7520'
TIFF_SHA256='72d30b4a0c95ef8e15ebab52d1fe4f21ead5e1f7a48e0d521db1fa2490e90ada'
PIXEL_SHA256='2e86ad1ef5149fd64d25f531ddd46df38c15de2cb5ad78cf69bc26223a289fda'
SIZE=(4920,1920)

def digest(data):
    return hashlib.sha256(data).hexdigest()

def rebuild(png):
    if Image.__version__!='12.3.0':
        raise ValueError('Use pinned Pillow 12.3.0')
    if digest(png)!=PNG_SHA256:
        raise ValueError('Unexpected PNG bytes')
    with Image.open(io.BytesIO(png)) as im:
        if im.size!=SIZE or im.mode!='RGBA' or digest(im.tobytes())!=PIXEL_SHA256:
            raise ValueError('Unexpected source pixels')
        buf=io.BytesIO()
        im.save(buf,format='TIFF',dpi=(600,600),compression='raw')
        raw=buf.getvalue()
    if len(raw)!=37785806 or digest(raw)!=TIFF_SHA256:
        raise ValueError('Reconstruction differs from historical TIFF')
    return raw

if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('png',type=Path);a.add_argument('output',type=Path);args=a.parse_args()
    raw=rebuild(args.png.read_bytes())
    with args.output.open('xb') as f:f.write(raw)
    print(f'{len(raw)} bytes SHA-256 {digest(raw)}')
