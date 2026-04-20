# Prompt for Panraf Hospital Website Development

**Role**: You are an expert Senior Web Developer and UI/UX Designer specializing in modern, high-performance medical websites.

**Task**: Create a stunning, responsive, and feature-rich website for **Panraf Hospital**.
**Tech Stack**: HTML5, Bootstrap 5, Custom CSS3, Vanilla JavaScript.

## 1. Design & Aesthetic

- **Theme**: Use varying shades of **Aqua Green** as the primary brand color.
- **Visual Style**: Premium, clean, and modern. Implement "Glassmorphism" for cards and overlays.
- **Animations**: Add smooth scroll reveal animations, hero tint fadings, and hover transitions. The site must feel "alive".
- **Dark Mode**: Implement a fully functional Dark/Light mode toggle button in the navbar.
  - _Light Mode_: Clean white/off-white backgrounds with Aqua Green accents.
  - _Dark Mode_: Deep slate/grey backgrounds with vibrant Aqua text/borders.

## 2. Core Structure & Content

### Header / Navigation (Uniform across all pages)

- Sticky modern Navbar.
- Logo (Panraf Hospital).
- Links: Home, Departments, Doctors, About, Contact.
- **Action**: Dark/Light Mode Toggle Switch.

### Home Page Sections

1.  **Hero Section**:
    - Full-screen impactful background image (use images from `img/Patient care` or similar).
    - Gradient tint overlay (fading effect).
    - Headline: "World-Class Care at Panraf Hospital".
    - CTA Buttons: "Book Appointment", "Emergency".
2.  **Info Strip**:
    - Highlights: Open 24/7, Visiting Hours, Ambulance Availability.
3.  **About Summary**:
    - Brief introduction.
    - Mention **MD Dr. Odia Festus** and **Director Admin Dr. Nelson Odia**.
    - Mention Locations: **HQ in Nyanya (Phase 4, Abuja)**, branches in **Masaka** and **Kurudu**.
4.  **Departments (Animated Grid)**:
    - Display cards for: ADMIN, LEGAL, NURSING, LAB, RADIOLOGY, DENTAL, OPTOMETRY, KITCHEN, STORE, RECORDS, NHIS, SANITARY, SECURITY.
    - Each card should include an icon/image and a logical short description.
    - Add hover effects (lift up, glow).
5.  **Meet Our Doctors**:
    - A summary section featuring doctor profiles (use `img/Doctors`).
6.  **Patient Score / Stats**:
    - Animated counters for "Happy Patients", "Years of Experience", "Qualified Doctors".
7.  **Footer**:
    - Full addresses for all 3 branches.
    - Social media links & Copyright.

## 3. Technical Requirements

- **Responsive**: Mobile-first design using Bootstrap grid.
- **File Structure**:
  - `index.html`: Main structure.
  - `css/style.css`: All custom styles and animation classes.
  - `js/main.js`: Logic for the theme toggle, sticky nav, and scroll animations.
- **Images**: Assume an `img` folder exists with subfolders: `Lab`, `Doctors`, `Patient care`, `Immunization`. Use placeholders or relative paths like `img/Doctors/doc1.jpg` in the code.

## 4. Deliverable

Provide the complete, production-ready code for `index.html`, `style.css`, and `script.js`. Ensure the design is breathtaking and meets the "stunning" criteria.
