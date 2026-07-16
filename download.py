import urllib.request
import re
import os
import ssl

ssl._create_default_https_context = ssl._create_unverified_context

url = "https://aurelia-showcase-studio.lovable.app"
html_path = "index.html"

# Download HTML
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
with urllib.request.urlopen(req) as response:
    html = response.read().decode('utf-8')

# Find all assets
assets = re.findall(r'(?:href|src)="(/assets/[^"]+)"', html)
assets = list(set(assets))

os.makedirs('assets', exist_ok=True)

for asset in assets:
    asset_url = url + asset
    local_path = "." + asset
    try:
        print(f"Downloading {asset_url} to {local_path}")
        req = urllib.request.Request(asset_url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req) as response:
            with open(local_path, 'wb') as f:
                f.write(response.read())
    except Exception as e:
        print(f"Failed to download {asset}: {e}")

# Replace /assets/ with ./assets/
html = html.replace('="/assets/', '="./assets/')
html = html.replace("url('/assets/", "url('./assets/")
with open(html_path, 'w', encoding='utf-8') as f:
    f.write(html)

print("Done!")
