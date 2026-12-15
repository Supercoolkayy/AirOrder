"""Assets for the local desks, recorded evidence and browser practice bookings."""
from pathlib import Path

WEB = Path(__file__).resolve().parent / 'web'
ASSETS = {
    'stations.json': 'application/json; charset=utf-8',
    'app.js': 'text/javascript; charset=utf-8',
    'studio.js': 'text/javascript; charset=utf-8',
    'listener.js': 'text/javascript; charset=utf-8',
    'style.css': 'text/css; charset=utf-8',
    'listener.webp': 'image/webp',
    'brand/mark.svg': 'image/svg+xml',
    'brand/wordmark.svg': 'image/svg+xml',
    'brand/Barlow-Regular.ttf': 'font/ttf',
    'brand/Barlow-SemiBold.ttf': 'font/ttf',
    'brand/BarlowCondensed-Bold.ttf': 'font/ttf',
    'brand/Barlow-OFL.txt': 'text/plain; charset=utf-8',
    'brand/BarlowCondensed-OFL.txt': 'text/plain; charset=utf-8',
}


def copy_interface(destination):
    for name in ('index.html', *ASSETS):
        content = (WEB / name).read_bytes()
        if name == 'index.html':
            content = content.replace(b'<body>', b'<body data-mode="replay">', 1)
            content = content.replace(b'<script defer src="./app.js"></script>',
                                      b'<script defer src="./studio.js"></script>\n  <script defer src="./app.js"></script>')
        path = destination / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content)
