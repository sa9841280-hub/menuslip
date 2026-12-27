# menuslip
MenuSlip makes phone-ready WhatsApp lunch menus for tiffin sellers. ₹149 covers one PNG, up to ten dishes and one revision. Collect by UPI after preview approval.

## Make a card

Use Python 3, Pillow and DejaVu Sans regular/bold fonts (on Debian, fonts-dejavu-core). Install dependencies with `python -m pip install -r requirements.txt`. Copy sample.json outside the public repository, edit the fields and run `python menu.py /path/to/menu.json /path/to/menu.png`. Use whole rupee prices and short single-line labels. This template supports English menu text. Open the PNG before delivery.

## Publish

Serve main from the repository root in GitHub Pages settings. Share the site directly in buyer conversations so customers can reply to order. Keep client files and payment details private.
