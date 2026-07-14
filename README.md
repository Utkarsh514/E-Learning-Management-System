<div align="center">

# 🎓 EduLearners — E-Learning Management System

### _Learn Job-Ready Skills. Anytime. Anywhere._

[![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)](https://developer.mozilla.org/en-US/docs/Web/HTML)
[![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white)](https://developer.mozilla.org/en-US/docs/Web/CSS)
[![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)](https://developer.mozilla.org/en-US/docs/Web/JavaScript)
[![Bootstrap](https://img.shields.io/badge/Bootstrap-563D7C?style=for-the-badge&logo=bootstrap&logoColor=white)](https://getbootstrap.com/)
[![SCSS](https://img.shields.io/badge/SCSS-CC6699?style=for-the-badge&logo=sass&logoColor=white)](https://sass-lang.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg?style=for-the-badge)](LICENSE)

<br/>

A fully responsive, modern **E-Learning Management System** built with HTML, CSS, JavaScript, and Bootstrap. EduLearners provides a complete educational platform experience featuring course management, student & teacher dashboards, an AI chatbot, gamification, certificates, and more.

<br/>

[🌐 Live Demo](#-live-demo) · [📸 Screenshots](#-screenshots) · [✨ Features](#-features) · [🚀 Getting Started](#-getting-started) · [📂 Project Structure](#-project-structure)

</div>

---

## 📸 Screenshots

### 🔐 Login Page
<p align="center">
  <img src="screenshots/login-page.png" alt="Login Page" width="80%"/>
</p>

### 👨‍🎓 Student Dashboard
<p align="center">
  <img src="screenshots/student-dashboard.png" alt="Student Dashboard" width="80%"/>
</p>

### 📖 Course Detail
<p align="center">
  <img src="screenshots/course-detail.png" alt="Course Detail Page" width="80%"/>
</p>

### 📝 Course Quiz
<p align="center">
  <img src="screenshots/course-quiz.png" alt="Course Quiz" width="80%"/>
</p>

### 📊 Analytics Dashboard
<p align="center">
  <img src="screenshots/analytics-dashboard.png" alt="Analytics Dashboard" width="80%"/>
</p>

---

## ✨ Features

### 🏠 Core Pages
- **Home Page** — Hero section, featured courses, stats counter & quick navigation
- **Courses Catalog** — Browse, search & filter courses across multiple categories
- **Course Detail** — In-depth course info with curriculum, instructor profile & reviews
- **About Us** — Platform mission, team members & achievements
- **Contact** — Contact form with map integration
- **Testimonials** — Student reviews displayed in an interactive carousel

### 👨‍🎓 User Dashboards
- **Student Dashboard** — Track enrolled courses, progress analytics, achievements & certificates
- **Teacher Dashboard** — Manage courses, view student analytics & engagement metrics

### 🔐 Authentication
- **Login & Signup** — Clean, modern authentication pages with form validation
- Supabase integration for backend authentication

### 🤖 Smart Features
- **AI Chatbot** — Intelligent assistant for student queries and navigation help
- **Dark Mode** — Toggle between light and dark themes site-wide
- **Gamification** — Points, badges & leaderboard to boost student engagement
- **Certificates** — Auto-generated certificates on course completion
- **Analytics Dashboard** — Visual charts & insights for learning progress

### 🎨 Design & UX
- **Fully Responsive** — Optimized for desktop, tablet & mobile screens
- **Modern UI** — Glassmorphism, smooth gradients & micro-animations
- **Collapsible Sidebar** — Smart navigation for dashboard pages
- **Google Fonts** — Nunito & Heebo for elegant typography
- **Font Awesome Icons** — Rich icon set throughout the interface

---

## 🛠️ Tech Stack

| Technology | Purpose |
| :--- | :--- |
| **HTML5** | Semantic page structure |
| **CSS3 / SCSS** | Styling, animations & responsive design |
| **JavaScript (ES6+)** | Interactivity, chatbot, gamification logic |
| **Bootstrap 5** | Grid system & responsive components |
| **Font Awesome** | Iconography |
| **Owl Carousel** | Testimonial & course carousels |
| **WOW.js + Animate.css** | Scroll-triggered animations |
| **Supabase** | Backend authentication & database |

---

## 🚀 Getting Started

### Prerequisites

- A modern web browser (Chrome, Firefox, Edge, Safari)
- [Git](https://git-scm.com/) installed on your machine
- _(Optional)_ [Live Server](https://marketplace.visualstudio.com/items?itemName=ritwickdey.LiveServer) VS Code extension for local development

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/Utkarsh514/E-Learning-Management-System.git

# 2. Navigate into the project directory
cd E-Learning-Management-System

# 3. Open in your browser
open index.html
# or use Live Server in VS Code
```

> **Tip:** For the best development experience, use the [Live Server](https://marketplace.visualstudio.com/items?itemName=ritwickdey.LiveServer) extension in VS Code — it gives you hot reloading and a local dev server.

---

## 📂 Project Structure

```
E-Learning-Management-System/
│
├── index.html                  # 🏠 Home page
├── about.html                  # ℹ️  About us page
├── courses.html                # 📚 Courses catalog
├── course.html                 # 📖 Individual course detail
├── contact.html                # 📬 Contact page
├── testimonial.html            # 💬 Testimonials page
├── instructor.html             # 👨‍🏫 Instructor profiles
├── single.html                 # 📄 Single course view
├── analytics.html              # 📊 Analytics dashboard
├── student-dashboard.html      # 👨‍🎓 Student dashboard
├── teacher-dashboard.html      # 👩‍🏫 Teacher dashboard
├── login.html                  # 🔐 Login page
├── signup.html                 # 📝 Signup page
│
├── css/
│   ├── style.css               # Main stylesheet
│   ├── auth.css                # Authentication styles
│   ├── features.css            # Feature-specific styles
│   └── bootstrap.min.css       # Bootstrap framework
│
├── js/
│   ├── main.js                 # Core application logic
│   ├── auth.js                 # Authentication handling
│   ├── chatbot.js              # AI chatbot logic
│   ├── courses-data.js         # Course data & management
│   ├── dark-mode.js            # Dark mode toggle
│   ├── enrollment.js           # Course enrollment logic
│   ├── gamification.js         # Points & badges system
│   ├── certificate.js          # Certificate generation
│   └── supabase-config.js      # Supabase configuration
│
├── img/                        # 🖼️  Image assets
├── lib/                        # 📦 Third-party libraries
│   ├── animate/                # Animate.css
│   ├── easing/                 # jQuery easing
│   ├── owlcarousel/            # Owl Carousel
│   ├── waypoints/              # Waypoints.js
│   └── wow/                    # WOW.js
│
├── scss/                       # 🎨 SCSS source files
│   ├── bootstrap/              # Bootstrap SCSS
│   └── bootstrap.scss          # Bootstrap entry point
│
├── screenshots/                # 📸 App screenshots for README
│   ├── student-dashboard.png
│   ├── course-detail.png
│   ├── course-quiz.png
│   ├── login-page.png
│   └── analytics-dashboard.png
│
└── .gitignore                  # Git ignore rules
```

---

## 🌐 Live Demo

> 🔗 _Deploy to [GitHub Pages](https://pages.github.com/), [Netlify](https://www.netlify.com/), or [Vercel](https://vercel.com/) and add your live link here!_

---

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. **Fork** the repository
2. **Create** a feature branch (`git checkout -b feature/amazing-feature`)
3. **Commit** your changes (`git commit -m 'Add amazing feature'`)
4. **Push** to the branch (`git push origin feature/amazing-feature`)
5. **Open** a Pull Request

---

## 📄 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

---

## 👨‍💻 Author

**Utkarsh**
- GitHub: [@Utkarsh514](https://github.com/Utkarsh514)

---

<div align="center">

### ⭐ If you found this project useful, give it a star!

Made with ❤️ for learners everywhere

</div>
