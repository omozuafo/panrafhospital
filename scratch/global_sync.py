import os
import re

# Paths
base_dir = r'f:\Ludus\ANiGravity\Pnaraf'
index_path = os.path.join(base_dir, 'index.html')
dept_dir = os.path.join(base_dir, 'departments')

# 1. Read Canonical index.html
with open(index_path, 'r', encoding='utf-8') as f:
    index_content = f.read()

# Extract Navbar and Footer using simple but specific regex
nav_match = re.search(r'(<!-- Navbar -->\s*<nav.*?</nav>)', index_content, re.DOTALL)
footer_match = re.search(r'(<!-- Contact & Footer -->\s*<footer.*?</footer>)', index_content, re.DOTALL)

if not nav_match or not footer_match:
    print("Error: Could not find navbar or footer in index.html")
    exit(1)

canonical_nav = nav_match.group(1)
canonical_footer = footer_match.group(1)

# 2. Prepare adjusted versions for departments/ subfolder
def adjust_paths(text):
    # Prepend ../ to root-level assets
    text = text.replace('href="index.html"', 'href="../index.html"')
    text = text.replace('href="about.html"', 'href="../about.html"')
    text = text.replace('href="services.html"', 'href="../services.html"')
    text = text.replace('href="departments/', 'href="') # Links to other depts from within depts/
    text = text.replace('src="img/', 'src="../img/')
    text = text.replace('src="js/', 'src="../js/')
    text = text.replace('href="css/', 'href="../css/')
    
    # Special fix for the "Home" link which might have #home in index.html
    text = text.replace('href="../index.html#home"', 'href="../index.html"')
    
    return text

dept_nav = adjust_paths(canonical_nav)
dept_footer = adjust_paths(canonical_footer)

# 3. Apply to all dept files
dept_files = [f for f in os.listdir(dept_dir) if f.endswith('.html')]

for filename in dept_files:
    path = os.path.join(dept_dir, filename)
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Replace Navbar
    # Search for any <nav> block and replace it
    content = re.sub(r'<!-- Navbar -->\s*<nav.*?</nav>', dept_nav, content, flags=re.DOTALL)
    # Also replace footer
    content = re.sub(r'<!-- Contact & Footer -->\s*<footer.*?</footer>', dept_footer, content, flags=re.DOTALL)
    
    # Ensure id="contact" is used if it was id="footer"
    # (The canonical footer already has id="contact")
    
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Synchronized {filename}")

print("Global synchronization complete.")
