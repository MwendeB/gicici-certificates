"""Build certificates.json and one QR code per participant.

Usage:
    pip install "qrcode[pil]"
    python make_certificates.py https://<github-username>.github.io/gicici-certificates/

Reads participants.csv (one column: name). Certificate numbers are given in
order (GDH-BC-0001, GDH-BC-0002, ...) and QR images are written to qr/.
"""
import csv
import json
import sys
from pathlib import Path

import qrcode

PROGRAMME = "10-Day Digital Boot Camp"
DATES = "30 November – 11 December 2026"
ISSUED = "11 December 2026"
PREFIX = "GDH-BC-"

base = sys.argv[1].rstrip("/") + "/" if len(sys.argv) > 1 else ""
if not base:
    sys.exit("Give the site's address, e.g. https://username.github.io/gicici-certificates/")

here = Path(__file__).parent
names = [r["name"].strip() for r in csv.DictReader(open(here / "participants.csv", encoding="utf-8")) if r.get("name", "").strip()]

certs = []
(here / "qr").mkdir(exist_ok=True)
for i, name in enumerate(names, start=1):
    cid = f"{PREFIX}{i:04d}"
    certs.append({"id": cid, "name": name, "programme": PROGRAMME, "dates": DATES, "issued": ISSUED, "status": "valid"})
    qr = qrcode.QRCode(border=2, box_size=12, error_correction=qrcode.constants.ERROR_CORRECT_M)
    qr.add_data(f"{base}?id={cid}")
    qr.make(fit=True)
    qr.make_image(fill_color="#00419A", back_color="white").save(here / "qr" / f"{cid}.png")

(here / "certificates.json").write_text(json.dumps(certs, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"{len(certs)} certificates written")
