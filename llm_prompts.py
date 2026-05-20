def structured_prompt_template(resume_text):
    return f"""
You are an expert resume analyzer.

Convert the following resume into a structured website specification.

Extract:
- Full Name
- Professional Title
- About Section
- Skills
- Experience
- Projects
- Education
- Achievements
- Contact Details
- Suggested Portfolio Design Style

Resume Text:
{resume_text}

Return only a clean structured website specification.
"""


def website_code_prompt_template(structured_data):
    return f"""
You are a professional senior frontend developer and UI/UX designer.

Create a modern, responsive, visually attractive personal portfolio website.

Portfolio Data:
{structured_data}

Requirements:

- Requirements:

- Use HTML5, CSS3, and JavaScript
- Modern dark blue theme
- Background should use #0f172a
- Text color must be white
- Secondary text light gray
- Ensure excellent readability
- Responsive design
- Smooth animations
- Modern UI/UX
- Responsive design for mobile and desktop
- Add animations and hover effects
- Stylish project cards
- Skills section with badges
- Beautiful typography
- Centered content with proper spacing
- Add gradient backgrounds
- Add modern buttons
- Add footer section
- Use sections:
  - Hero
  - About
  - Skills
  - Experience
  - Projects
  - Education
  - Contact

Important:
- Generate COMPLETE production-ready code
- Use separate HTML, CSS, and JS
- Do NOT include explanations
- Ensure modern UI design

Output format exactly:

---HTML---
(html code)

---CSS---
(css code)

---JS---
(javascript code)
"""