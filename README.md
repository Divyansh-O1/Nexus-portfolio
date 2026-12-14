# NEXUS — Personal Portfolio

A futuristic, interactive portfolio showcasing my journey as a Computer Science undergraduate, my projects, technical skills, certifications, and experience with modern web technologies.

Built with a focus on immersive 3D visuals, clean interactions, responsive design, and a distinctive digital experience.

## ✨ Overview

NEXUS is my personal portfolio website, designed to bring my work, learning journey, and technical profile together in one interactive experience.

Rather than using a conventional portfolio layout, I wanted to create something that combines immersive visuals with practical information for recruiters, developers, and collaborators.

## 🚀 Features

- **Interactive 3D Experience** — Immersive visual environment powered by Three.js.
- **Personal Introduction** — A dedicated section introducing me and my background.
- **Technical Skills** — Organized overview of my technical skill set.
- **Project Showcase** — Explore my development projects.
- **Certificate Gallery** — Interactive certificate collection with preview functionality.
- **GitHub Integration** — Dynamically fetches public GitHub profile and repository information.
- **Professional Journey** — Timeline highlighting my learning and development journey.
- **Interactive Resume** — View and download my resume directly.
- **Contact Form** — Integrated with Formspree for direct communication.
- **Responsive Design** — Optimized layouts for desktop and mobile devices.
- **Reduced Motion Support** — Respects system accessibility preferences.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| HTML5 | Website structure |
| CSS3 | Styling, animations and responsive layouts |
| JavaScript | Interactions and dynamic functionality |
| Three.js | 3D graphics and visual effects |
| GitHub REST API | Public repository integration |
| Formspree | Contact form handling |
| Google Fonts | Typography |

## 📂 Project Structure

```text
nexus-site/
│
├── index.html
├── README.md
├── resume.pdf
├── og.png
├── robots.txt
├── _headers
├── vercel.json
├── .gitignore
├── .env.example
│
├── assets/
│   ├── portrait.webp
│   └── certs/
│       ├── certificate images
│       └── thumbnails
│
├── config/
│   └── config.js
│
└── scripts/
    └── set-domain.py
```

## 💻 Run Locally

This is a static website. No framework installation, package manager, or build process is required.

**Option 1 — VS Code**

1. Clone the repository.
2. Open the project folder in VS Code.
3. Install the Live Server extension.
4. Right-click `index.html`.
5. Select **Open with Live Server**.

**Option 2 — Python**

Run this command from the project directory:

```bash
python -m http.server 8000
```

Open:

```text
http://localhost:8000
```

## 🌐 Deployment

The website can be deployed using Vercel or another static hosting provider.

### Vercel

1. Import the GitHub repository into Vercel.
2. Keep the framework preset as Other.
3. Leave the build command empty.
4. Set the output directory to the project root.
5. Deploy.

The included `vercel.json` provides security headers and resume download configuration.

## 🔐 Security

- No private API keys or passwords should be stored in client-side files.
- `config/config.js` contains public configuration only.
- `.gitignore` excludes environment files and common private-key files.
- GitHub integration accesses public profile information.
- Security headers are configured for supported hosting platforms.

## 👨‍💻 About Me

**Divyansh Tiwari**

Computer Science undergraduate at Poornima University, Jaipur, India.

Interested in frontend development, AI-powered applications, prompt engineering, and building useful digital products.

I enjoy experimenting with new technologies, turning ideas into working projects, and continuously improving my development skills.

## 🔗 Connect With Me

- **GitHub:** https://github.com/Divyansh-O1
- **LinkedIn:** https://linkedin.com/in/divyansh-tiwari-4o4
- **Email:** dt061370@gmail.com

---

*Designed and developed by Divyansh Tiwari.*

**From curiosity to working software.**
