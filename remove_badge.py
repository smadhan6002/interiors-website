import re

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Remove the <aside id="lovable-badge"> element and the script that follows it
# We will match from <aside id="lovable-badge" all the way to </script> just before </body>
cleaned_html = re.sub(r'<aside\s+id="lovable-badge".*?</script>', '', html, flags=re.DOTALL)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(cleaned_html)

print("Badge removed.")
