# amaal exports - Premium Spice Exporters Website

A stunning, premium static website built for **amaal exports**, a merchant exporter specializing in sourcing, quality assurance, and international distribution of high-grade spices from India.

## Features
- **Visual Excellence**: Rich, dark-mode aesthetic with warm spice gradients (saffron orange, paprika red) and high-quality photography.
- **Micro-Animations**: Scroll-triggered fade-in and slide-in animations using `IntersectionObserver`.
- **Responsive Layout**: Designed from the ground up to scale gracefully across mobile, tablet, and desktop viewports.
- **Serverless B2B Lead Form**: Powered by Web3Forms to deliver client inquiries directly to `amaalexport@gmail.com` without needing a backend server.
- **Interactive Branding**: Scaled and centered custom logo.

## Local Development

You can run this project locally using the provided lightweight server implementations.

### Option 1: PowerShell Local Server (No dependencies required)
Run the following in PowerShell:
```powershell
powershell -ExecutionPolicy Bypass -File server.ps1
```
Then visit [http://localhost:8080](http://localhost:8080) in your browser.

### Option 2: Python / Flask Server
1. Install Python (make sure to select **"Add Python to PATH"** during installation).
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Set up the `.env` file with your sender email credentials.
4. Run the app:
   ```bash
   python app.py
   ```

## Production Deployment (GitHub Pages)

This repository is optimized to be hosted on **GitHub Pages** as a fully static website.

1. Create a public repository on GitHub.
2. Upload all files (excluding files in `.gitignore`).
3. Enable GitHub Pages in the repository **Settings -> Pages** tab by deploying from the `main` branch.
4. Make sure your Web3Forms access key is inserted in `scripts/main.js` so that the contact form works in production.
