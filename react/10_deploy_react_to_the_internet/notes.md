# 🚀 Deploying React to the Internet (Lesson 10)

> **Goal:** Understand how React apps are built, deployed, and served in real systems 🌍

---

## 🌐 What “Deploying” Means

* Making your app accessible on the internet
* Frontend and backend run on **different machines**
* Users access the app via **domain + browser**

---

## 🧱 React Build Step (IMPORTANT)

* React **must be compiled** before deployment
* Converts React code into optimized static files

**Command:**

```bash
npm run build
```

**Output:**

* `build/` folder
* Contains only **HTML, CSS, JS**

> After build, React is no longer “React” — just static files ⚛️➡️📄

---

## 🌍 Ways to Deploy a React App

### Static Hosting (Frontend Only)

* GitHub Pages
* Netlify
* S3 (AWS)

✔ Works only for **HTML/CSS/JS**
❌ No backend logic

---

### Cloud Platforms (Concept)

**AWS = collection of services**

* **EC2** 🖥️ → rent a virtual computer (IaaS)
* **Elastic Beanstalk** ⚙️ → managed deployment (PaaS)

---

## 🏗️ Backend Architecture Concepts

* Backend server → handles logic & APIs
* Database → separate machine 🗄️
* File storage → images/videos on separate server 📦
* Load balancer → distributes traffic 🔀

> One app = multiple machines working together

---

## 🐳 Deploying React with Docker

**Why Docker?**

* Same environment everywhere
* Easy to deploy
* Full control over system

---

### Dockerfile (React + Nginx)

```dockerfile
FROM node:18 AS build
WORKDIR /app
COPY package*.json ./
RUN npm install
COPY . .
RUN npm run build

FROM nginx:alpine
COPY --from=build /app/build /usr/share/nginx/html
EXPOSE 80
```

---

### Docker Compose (Simple)

```yaml
version: "3.8"

services:
  frontend:
    build: .
    ports:
      - "80:80"
```

Run with:

```bash
docker compose up -d
```

---

## 🌐 Nginx Role

* Serves React static files
* Handles HTTPS 🔐
* Reverse proxy to backend
* Can do basic load balancing

---

## 🔐 Domain & HTTPS

* Domain → points to server IP
* HTTPS → SSL certificate
* Let’s Encrypt → free SSL
* Common tools: **Nginx + Certbot**

---

## ⚙️ CI/CD (Automation Idea)

**Typical flow:**

1. Push code to GitHub
2. Run tests 🧪
3. Build React app 🏗️
4. Deploy to server 🚀

---

### GitHub Actions (Concept Example)

```yaml
name: React CI/CD

on:
  push:
    branches: [main]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - run: npm install
      - run: npm test
      - run: npm run build
```

> Automates testing + building on every push

---

## 🧠 Key Mental Models

* React builds → static files
* Frontend and backend are separate
* Databases and storage are separate servers
* Docker standardizes environments
* CI/CD removes manual deployment work

---

## ✅ Lesson 10 Summary (TL;DR)

* 🚀 React apps must be built before deployment
* 🌍 Static files are served to users
* 🖥️ Backend, DB, storage are separate machines
* 🐳 Docker simplifies deployment
* 🌐 Nginx serves and secures the app
* ⚙️ CI/CD automates testing and delivery
