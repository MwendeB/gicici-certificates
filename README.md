# Gicici Digital Hub – Certificate Verification

Anyone who scans the QR code on a certificate lands on this page and sees whether it is genuine.

## Publish on GitHub Pages
1. Create a public repository named `gicici-certificates` and upload all these files.
2. Go to **Settings → Pages**, set Source to **Deploy from a branch**, then pick branch `main` and folder `/ (root)`.
3. Your site will be at `https://<your-username>.github.io/gicici-certificates/`.

## Add participants and make QR codes
1. Put one name per line in `participants.csv`, under the `name` header.
2. Run `pip install "qrcode[pil]"`, then `python make_certificates.py https://<your-username>.github.io/gicici-certificates/`.
3. Commit the new `certificates.json` and `qr/` folder. `qr/GDH-BC-0001.png` goes on the first person's certificate, and so on.

To revoke a certificate, set its `"status"` to `"revoked"` in `certificates.json`.
