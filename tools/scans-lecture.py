"""Produire les copies de lecture explicitement vérifiées ; ne jamais réécrire les scans."""
import hashlib
import json
import re
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
CREDIT = 'Crédit porté sur les scans : Mouhamadou Ka, professeur au LCOFT.'
CALIBRATION = 'sujets/g2/2001/s2.jpg'

def verified_scan(source, digest):
    data = (ROOT / source).read_bytes()
    if hashlib.sha256(data).hexdigest() != digest:
        raise ValueError(f'Scan modifié : {source}')
    raw = Image.open(ROOT / source)
    if raw.size != (1000, 1416):
        raise ValueError(f'Dimensions différentes : {source}')
    return raw

def nearby(mask, radius=26):
    """Nombre de pixels d’appui dans une fenêtre de 53 × 53."""
    padded = np.pad(mask, radius, mode='symmetric')
    i = np.pad(padded.cumsum(0, dtype=np.int32).cumsum(1, dtype=np.int32),
               ((1, 0), (1, 0)))
    width = 2*radius+1
    return i[width:, width:] - i[:-width, width:] - i[width:, :-width] + i[:-width, :-width]

def main():
    registry = json.loads((ROOT / 'tools/scans-lecture.json').read_text(encoding='utf-8'))
    cal = verified_scan(CALIBRATION, registry[CALIBRATION]['original_sha256']).convert('L')
    gray = np.asarray(cal, dtype=np.float32)
    y, x = np.indices(gray.shape)
    band = (x >= 108) & (x < 896) & (np.abs(y+x-1200) < 71)
    mark = np.where(band & (gray < 253), 255-gray, 0)
    strong = mark > 35
    context = nearby(strong)
    area = 53*53
    for source, row in registry.items():
        m = re.fullmatch(r'sujets/((?:(?:g2|rempl)/)?\d{4}/[sc][1-9]\d*)\.jpg', source)
        if not m or row['image'] != f'sujets-lecture/{m[1]}.webp':
            raise ValueError(f'Chemin hors périmètre : {source}')
        src = verified_scan(source, row['original_sha256']).convert('RGB')
        image = np.asarray(src)
        intensity = np.mean(image, axis=2)
        sample = intensity[strong]
        ratio = np.median((255-sample)/mark[strong])
        layer = mark
        if row.get('method') == 'zones':
            # Ces pages contiennent des figures collées par-dessus le filigrane.
            # Ne traiter que les zones où la forme exacte est encore observable.
            match = (np.abs(intensity-gray) <= 13) & strong
            supported = (context >= .035*area) & (nearby(match) >= .48*context)
            for x0,y0,x1,y1 in row.get('protected', []):
                supported[y0:y1,x0:x1]=False
            if np.mean(supported[strong]) < .10:
                raise ValueError(f'Surimpression locale non confirmée : {source}')
            layer = mark*supported
        elif not (.89 <= ratio <= 1.12 and np.mean(sample < 226) >= .945):
            raise ValueError(f'Filigrane différent de la référence vérifiée : {source}')
        transmission = (255-layer) / 255
        gain = np.clip((intensity-45)/65, 0, 1)
        result = np.rint(image+(image/transmission[:,:,None]-image)*gain[:,:,None]).clip(0,255).astype('uint8')
        unchanged = (layer == 0) | (intensity <= 45)
        if not np.array_equal(result[unchanged],image[unchanged]):
            raise ValueError(f'Pixels hors correction touchés : {source}')
        target = ROOT / row['image']
        target.parent.mkdir(parents=True, exist_ok=True)
        copy = Image.fromarray(result)
        metadata = copy.getexif()
        metadata[270] = f'Copie de lecture. {CREDIT} Original : {source}'
        copy.save(target, lossless=True, method=3, exif=metadata.tobytes())
        with Image.open(target) as written:
            if not np.array_equal(np.asarray(written.convert('RGB')), result):
                raise ValueError(f'Copie illisible : {target}')
    print(f'{len(registry)} copies de lecture produites, scans originaux inchangés.')

if __name__ == '__main__':
    main()
