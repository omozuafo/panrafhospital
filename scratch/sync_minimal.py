import os

dir_path = r'f:\Ludus\ANiGravity\Pnaraf\departments'
files = [f for f in os.listdir(dir_path) if f.endswith('.html')]

# We'll just replace the whole files for simplicity since we have their content 
# and it's mostly boilerplate.
# BUT that's risky if we don't have the middle content.

# Better: use very specific substring replacements that are likely found in all.

to_sync = [
    ('index.html#home', 'index.html'),
]

for filename in files:
    path = os.path.join(dir_path, filename)
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Simple direct replacements
    content = content.replace('index.html#home', 'index.html')
    content = content.replace('aria-label="Toggle Theme"', '') # Clean up first
    content = content.replace('id="theme-toggle"', 'id="theme-toggle" aria-label="Toggle Theme"')
    content = content.replace('id="footer"', 'id="contact"')
    
    # Locations normalization
    # Looking for the pattern of locations list
    # Because indentation varies, we'll try to match a large-ish static part
    
    # Note: this is a heuristic approach. If it fails, we'll know.
    
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)

print("Direct replacements completed.")
