import re

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Replace Email
html = html.replace('hello@aureliainteriors.com', 'nexawebstudio.team@gmail.com')

# Replace Phone (display)
html = html.replace('+91 12345 67890', '+91 8778910484')

# Replace Phone (tel link)
html = html.replace('tel:+911234567890', 'tel:+918778910484')

# Replace Address (comma format)
html = html.replace('14 Cunningham Lane, Bengaluru 560052', 'Chennai - 600001')

# Replace Address (br format)
html = html.replace('14 Cunningham Lane<br/>Bengaluru 560052', 'Chennai - 600001')

# Double check if any part of Cunningham lane is left
if 'Cunningham' in html:
    html = re.sub(r'14 Cunningham Lane.*?Bengaluru 560052', 'Chennai - 600001', html, flags=re.DOTALL)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)
print("Contact info updated successfully.")
