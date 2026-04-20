import os
import re

dir_path = r'f:\Ludus\ANiGravity\Pnaraf\departments'
files = [f for f in os.listdir(dir_path) if f.endswith('.html')]

# Canonical Mega Menu (adjusted paths)
mega_menu = """                <div class="row g-3">
                  <div class="col-lg-4 col-md-6">
                    <a class="dropdown-item" href="emergency.html"
                      ><i class="fas fa-ambulance me-2 icon-aqua"></i>
                      EMERGENCY</a
                    >
                  </div>
                  <div class="col-lg-4 col-md-6">
                    <a class="dropdown-item" href="admin-legal.html"
                      ><i class="fas fa-user-tie me-2 icon-aqua"></i> ADMIN &
                      LEGAL</a
                    >
                  </div>
                  <div class="col-lg-4 col-md-6">
                    <a class="dropdown-item" href="nursing.html"
                      ><i class="fas fa-user-nurse me-2 icon-aqua"></i>
                      NURSING</a
                    >
                  </div>
                  <div class="col-lg-4 col-md-6">
                    <a class="dropdown-item" href="laboratory.html"
                      ><i class="fas fa-flask me-2 icon-aqua"></i> LAB</a
                    >
                  </div>
                  <div class="col-lg-4 col-md-6">
                    <a class="dropdown-item" href="radiology.html"
                      ><i class="fas fa-x-ray logo-aqua"></i> RADIOLOGY</a
                    >
                  </div>
                  <div class="col-lg-4 col-md-6">
                    <a class="dropdown-item" href="dental.html"
                      ><i class="fas fa-tooth me-2 icon-aqua"></i> DENTAL</a
                    >
                  </div>
                  <div class="col-lg-4 col-md-6">
                    <a class="dropdown-item" href="optometry.html"
                      ><i class="fas fa-eye me-2 icon-aqua"></i> OPTOMETRY</a
                    >
                  </div>
                  <div class="col-lg-4 col-md-6">
                    <a class="dropdown-item" href="kitchen.html"
                      ><i class="fas fa-utensils me-2 icon-aqua"></i> KITCHEN</a
                    >
                  </div>
                  <div class="col-lg-4 col-md-6">
                    <a class="dropdown-item" href="pharmacy.html"
                      ><i class="fas fa-pills me-2 icon-aqua"></i> PHARMACY</a
                    >
                  </div>
                  <div class="col-lg-4 col-md-6">
                    <a class="dropdown-item" href="records.html"
                      ><i class="fas fa-file-medical me-2 icon-aqua"></i>
                      RECORDS</a
                    >
                  </div>
                  <div class="col-lg-4 col-md-6">
                    <a class="dropdown-item" href="sanitary.html"
                      ><i class="fas fa-broom me-2 icon-aqua"></i> SANITARY</a
                    >
                  </div>
                </div>"""

# Canonical Locations (adjusted paths)
locations = """            <ul class="list-unstyled text-muted d-flex flex-col gap-3">
              <li class="d-flex gap-3">
                <i class="fas fa-map-marker-alt text-aqua mt-1"></i>
                <div>
                  <strong class="text-white">Headquarters</strong><br />
                  Nyanya, Phase 4, Abuja
                </div>
              </li>
              <li class="d-flex gap-3">
                <i class="fas fa-map-marker-alt text-aqua mt-1"></i>
                <div>
                  <strong class="text-white">Masaka Branch</strong><br />
                  Masaka, Nasarawa State
                </div>
              </li>
              <li class="d-flex gap-3">
                <i class="fas fa-map-marker-alt text-aqua mt-1"></i>
                <div>
                  <strong class="text-white">Kurudu Branch</strong><br />
                  Kurudu, Abuja
                </div>
              </li>
            </ul>"""

for filename in files:
    file_path = os.path.join(dir_path, filename)
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Fix Home Link
    content = content.replace('index.html#home', 'index.html')
    
    # 2. Add Theme Toggle Label and fix content
    content = re.sub(r'id="theme-toggle"[^>]*>', 'id="theme-toggle" class="btn btn-sm btn-outline-aqua rounded-circle" aria-label="Toggle Theme">', content)
    content = content.replace('<i class="fas fa-moon" style="color: var(--dept-base)"></i>', '<i class="fas fa-moon"></i>')
    
    # 3. Synchronize Footers ID and location
    content = content.replace('id="footer"', 'id="contact"')
    
    # Use Regex to replace the mega menu block
    # Match the container of the mega menu
    content = re.sub(r'<div[^>]*class="dropdown-menu[^>]*mega-menu"[^>]*>.*?<div class="row g-3">.*?</div>.*?</div>', 
                     f'<div class="dropdown-menu glass-dropdown mega-menu" aria-labelledby="deptDropdown">{mega_menu}</div>', 
                     content, flags=re.DOTALL)
    
    # Use Regex to replace the locations block
    content = re.sub(r'<ul class="list-unstyled text-muted d-flex flex-col gap-3">.*?</ul>', 
                     locations, 
                     content, flags=re.DOTALL)

    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)

print("Synchronized all files in departments folder.")
