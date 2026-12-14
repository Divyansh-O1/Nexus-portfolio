# NEXUS: deploy guide

This folder is a complete static site. No build step is needed.

## Deploy on Vercel
1. Drag this folder into https://vercel.com/new (or run `vercel` inside it).
2. After you get your domain, replace `YOUR-DOMAIN` in `robots.txt` and `sitemap.xml`.
3. In `index.html`, change `og.png` in the two image meta tags to the full URL, e.g. `https://your-domain/og.png`.

## What works once deployed
- Live GitHub repositories (api.github.com), with retry and rate-limit handling.
- Contact form via Formspree (endpoint is set in `config/config.js`).
- Resume download (replace `resume.pdf` to update it).

## Updating content
Certificates, skills and timeline entries live inside `index.html` (search `CERTS`, `var S=`, `class="tl"`).

## Keys and APIs (safe handling)
- `config/config.js` holds PUBLIC settings only (the Formspree form URL, which is public by design).
- Real secrets (for example an AI model key) never go in this site's files. Put them in a `.env` file or in your host's Environment Variables (Vercel: Project Settings > Environment Variables) and read them only from a serverless function.
- `.gitignore` already blocks `.env`, `private/`, `secrets/` and key files from being committed.
- No feature on the site uses a private key today.

## Before launch (Day 10 additions)
- **Domain:** run `python3 scripts/set-domain.py https://your-real-domain.com` once. It adds the canonical link and og:url, makes og:image absolute, and fixes robots.txt and sitemap.xml. Until then those fields stay unset on purpose.
- **Security headers:** `vercel.json` sets a Content-Security-Policy and other headers. If you add a new script, font or API host, add it to the policy.
- **Three.js integrity (SRI):** run the command below and add `integrity="sha384-..." crossorigin="anonymous"` to the three.js script tag. It is not added yet because the hash must be computed from the live file.
  `curl -s https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js | openssl dgst -sha384 -binary | openssl base64 -A`
- `.vercelignore` keeps scripts, this README and `.env.example` off the public site.
