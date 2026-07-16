import re

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Make footer email clickable if it is inside <li> without <a>
html = html.replace('<li>nexawebstudio.team@gmail.com</li>', '<li><a href="mailto:nexawebstudio.team@gmail.com" class="hover:text-bronze transition-colors">nexawebstudio.team@gmail.com</a></li>')

# Make footer phone clickable if it is inside <li> without <a>
html = html.replace('<li>+91 8778910484</li>', '<li><a href="tel:+918778910484" class="hover:text-bronze transition-colors">+91 8778910484</a></li>')

# For the contact section, let's find the exact matches
html = html.replace('<p class="text-charcoal/80">nexawebstudio.team@gmail.com</p>', '<p class="text-charcoal/80"><a href="mailto:nexawebstudio.team@gmail.com" class="hover:text-bronze transition-colors">nexawebstudio.team@gmail.com</a></p>')
html = html.replace('<p class="text-charcoal/80">+91 8778910484</p>', '<p class="text-charcoal/80"><a href="tel:+918778910484" class="hover:text-bronze transition-colors">+91 8778910484</a></p>')

# If the contact section doesn't have `<p class="text-charcoal/80">`, let's just do a more generic replacement that avoids double-wrapping
# Let's find any nexawebstudio.team@gmail.com that is NOT already inside an href or >nexa...</a>
# It's easier to just do it via regex, but let's check what the HTML actually is in the contact section first.

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)
