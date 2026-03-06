# Interactive Developer Portfolio

> A high-performance, responsive single-page application (SPA) designed to dynamically showcase technical projects, skills, and professional experience.

---

## 🚀 Problem Statement

In a highly competitive tech job market, static resumes and generic GitHub profiles often fail to effectively communicate a developer's full capabilities to recruiters and engineering managers. There is a need for a centralized, interactive platform that not only lists experiences but visibly demonstrates frontend engineering skills, design aesthetics, and the ability to ship production-ready web applications.

---

## 💡 Solution & Architecture

I architected and developed a modern portfolio website prioritized for speed, accessibility, and visual impact.

**Key Technical Decisions:**
- **Core Technologies (HTML/CSS/JS):** Built without heavy frameworks to ensure absolute maximum performance (Lighthouse score of 100 on Performance) and fast First Contentful Paint (FCP).
- **Dynamic Content Integration:** Integrated the **GitHub REST API** to automatically fetch and render the latest public repositories, ensuring the portfolio is a "living document" that updates automatically when new code is pushed.
- **Intersection Observer API:** Utilized native browser APIs to create performant, scroll-linked reveal animations without the overhead of heavy third-party animation libraries.
- **Responsive Design:** Implemented a mobile-first CSS Grid and Flexbox layout strategy to ensure perfect rendering across all device viewports.

---

## 🛠️ Tech Stack

- **Frontend:** HTML5, CSS3 (Custom Properties, Grid/Flexbox), Vanilla JavaScript (ES6+)
- **APIs:** GitHub REST API v3
- **Deployment:** GitHub Pages / Vercel
- **Performance:** Optimized assets, lazy-loading, semantic HTML

---

## 📊 Results & Impact

- **Performance:** Achieved **100/100 Lighthouse scores** across Performance, Accessibility, Best Practices, and SEO.
- **Visibility:** Centralized scattered project links into a single, cohesive narrative, increasing inbound recruitment inquiries.
- **Maintainability:** The dynamic GitHub fetching significantly reduced the manual overhead of updating the site with new projects.

---

## 🔧 Installation & Usage

```bash
# 1. Clone the repository
git clone https://github.com/ADITY1AT/developer_portfolio
cd developer_portfolio

# 2. Serve locally (using Python's built-in server)
python -m http.server 8000

# 3. View in browser
# Open http://localhost:8000
```
---

## 📸 Screenshots / Demo

> *Add full-page screenshots of the Desktop and Mobile views here.*

---

## 🙋 Author

**Aditya Kumar Parashar**
- GitHub: [https://github.com/ADITY1AT](https://github.com/ADITY1AT)
- LinkedIn: [https://www.linkedin.com/in/aditya-kumar-parashar-631218371/](https://www.linkedin.com/in/aditya-kumar-parashar-631218371/)
- LeetCode: [https://leetcode.com/u/AdiitYA12_1/](https://leetcode.com/u/AdiitYA12_1/)

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).
