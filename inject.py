import re

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

injection = '\n<link rel="stylesheet" href="./assets/mobile-optimizations.css"/>\n<script defer src="./assets/mobile-menu.js"></script>\n</head><body>'
html = html.replace('</head><body>', injection)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)
