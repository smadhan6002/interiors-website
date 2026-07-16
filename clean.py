import re

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Remove the <style> block containing lovable-badge
html = re.sub(r'<style>.*?lovable-badge.*?</style>', '', html, flags=re.DOTALL)

# Remove the flock.js script
html = re.sub(r'<script defer src="/~flock.js".*?</script>', '', html)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)
print("Cleaned index.html")
