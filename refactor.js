const fs = require('fs');
const path = require('path');

const rootFiles = ['index.html', 'about.html', 'services.html'];
const deptDir = path.join(__dirname, 'departments');
let deptFiles = [];
if (fs.existsSync(deptDir)) {
    deptFiles = fs.readdirSync(deptDir)
        .filter(f => f.endsWith('.html'))
        .map(f => path.join('departments', f));
}
const allFiles = [...rootFiles, ...deptFiles];

const standardDropdownRoot = `
                <div class="row g-3">
                  <div class="col-lg-4 col-md-6">
                    <a class="dropdown-item" href="departments/emergency.html"
                      ><i class="fas fa-ambulance me-2 icon-aqua"></i>
                      EMERGENCY</a
                    >
                  </div>
                  <div class="col-lg-4 col-md-6">
                    <a class="dropdown-item" href="departments/admin-legal.html"
                      ><i class="fas fa-user-tie me-2 icon-aqua"></i> ADMIN &
                      LEGAL</a
                    >
                  </div>
                  <div class="col-lg-4 col-md-6">
                    <a class="dropdown-item" href="departments/nursing.html"
                      ><i class="fas fa-user-nurse me-2 icon-aqua"></i>
                      NURSING</a
                    >
                  </div>
                  <div class="col-lg-4 col-md-6">
                    <a class="dropdown-item" href="departments/laboratory.html"
                      ><i class="fas fa-flask me-2 icon-aqua"></i> LAB</a
                    >
                  </div>
                  <div class="col-lg-4 col-md-6">
                    <a class="dropdown-item" href="departments/radiology.html"
                      ><i class="fas fa-x-ray me-2 icon-aqua"></i> RADIOLOGY</a
                    >
                  </div>
                  <div class="col-lg-4 col-md-6">
                    <a class="dropdown-item" href="departments/dental.html"
                      ><i class="fas fa-tooth me-2 icon-aqua"></i> DENTAL</a
                    >
                  </div>
                  <div class="col-lg-4 col-md-6">
                    <a class="dropdown-item" href="departments/optometry.html"
                      ><i class="fas fa-eye me-2 icon-aqua"></i> OPTOMETRY</a
                    >
                  </div>
                  <div class="col-lg-4 col-md-6">
                    <a class="dropdown-item" href="departments/kitchen.html"
                      ><i class="fas fa-utensils me-2 icon-aqua"></i> KITCHEN</a
                    >
                  </div>
                  <div class="col-lg-4 col-md-6">
                    <a class="dropdown-item" href="departments/pharmacy.html"
                      ><i class="fas fa-pills me-2 icon-aqua"></i> PHARMACY</a
                    >
                  </div>
                  <div class="col-lg-4 col-md-6">
                    <a class="dropdown-item" href="departments/records.html"
                      ><i class="fas fa-file-medical me-2 icon-aqua"></i>
                      RECORDS</a
                    >
                  </div>
                  <div class="col-lg-4 col-md-6">
                    <a class="dropdown-item" href="departments/sanitary.html"
                      ><i class="fas fa-broom me-2 icon-aqua"></i> SANITARY</a
                    >
                  </div>
                </div>
`;

function getStandardDropdown(isRoot) {
  if (isRoot) return standardDropdownRoot;
  return standardDropdownRoot.replace(/href="departments\//g, 'href="');
}

allFiles.forEach(file => {
  if (!fs.existsSync(file)) return;
  let content = fs.readFileSync(file, 'utf8');

  // 1. Remove social media icons
  content = content.replace(/<div class="social-links[^>]*>[\s\S]*?<\/div>/g, '');

  // 2. Fix emergency button link (globally in nav and other possible scattered links, well mainly the nav one but let's be careful)
  content = content.replace(/href="[^"]*"([^>]*>Emergency<\/a\s*>)/g, 'href="tel:+2348000000000"$1');
  content = content.replace(/href="[^"]*"([^>]*>[\s\S]*?Emergency\s*<\/a\s*>)/g, 'href="tel:+2348000000000"$1');

  // 3. Standardize dropdown
  // Replace contents of mega-menu div
  const regex = /(<div[^>]*aria-labelledby="deptDropdown"[^>]*>)([\s\S]*?)(<\/div>\s*<\/li>)/;
  const match = content.match(regex);

  if (match) {
     const isRoot = !file.includes('departments');
     // Ensure we properly embed the inner HTML
     let newDropdownContent = getStandardDropdown(isRoot);
     content = content.replace(regex, '$1\n' + newDropdownContent + '              $3');
  }

  // Fallback if the previous regex missed some cases due to indentation
  const regexAlt = /(<div[^>]*aria-labelledby="deptDropdown"[^>]*>)([\s\S]*?)(<\/div>\s*<\/li>)/m;
  const matchAlt = content.match(regexAlt);
  if(!match && matchAlt) {
      const isRoot = !file.includes('departments');
      let newDropdownContent = getStandardDropdown(isRoot);
      content = content.replace(regexAlt, '$1\n' + newDropdownContent + '              $3');
  }

  fs.writeFileSync(file, content);
});

// Specific fix for radiology.html
const radiologyFile = path.join('departments', 'radiology.html');
if (fs.existsSync(radiologyFile)) {
  let radContent = fs.readFileSync(radiologyFile, 'utf8');
  radContent = radContent.replace('Forward your requisition forms to our digital intake, or call to schedule an imaging block.', 'Call to schedule an imaging block.');
  radContent = radContent.replace('>Upload Referral &amp; Book<', '>Make Schedule<');
  radContent = radContent.replace('>Upload Referral & Book<', '>Make Schedule<');
  radContent = radContent.replace(/href="[^"]*"\s*(class="btn[^>]*>Make Schedule<\/a>)/, 'href="tel:+2348000000000" $1');
  fs.writeFileSync(radiologyFile, radContent);
}

console.log('Refactoring complete.');
