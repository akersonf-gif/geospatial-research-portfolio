"""Retrieve the USGS 3DEP DEM for the regional Grass Valley study window."""
from pathlib import Path
import urllib.request, hashlib, json
root=Path(__file__).resolve().parent
m=json.loads((root/'source.json').read_text())
p=root/'grass_valley_dem.tif'
if not p.exists():
    with urllib.request.urlopen(m['export_url'],timeout=180) as r:
        data=r.read()
    if data[:4] not in (b'II*\x00',b'MM\x00*'):
        raise ValueError('Expected a GeoTIFF response')
    p.write_bytes(data)
assert hashlib.sha256(p.read_bytes()).hexdigest()==m['sha256'], 'Source snapshot differs; verify service revision rather than silently substituting.'
print('PASS: verified USGS DEM SHA-256')
