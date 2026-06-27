# DriveIQ — Complete Beginner Deployment Guide

---

## STEP 1: Install Python (if not already installed)

1. Go to https://www.python.org/downloads/
2. Click "Download Python 3.11" (or the latest version shown)
3. Run the installer. **Important:** Check the box that says "Add Python to PATH" before clicking Install
4. To verify, open Command Prompt (search "cmd" in Start menu) and type:
   ```
   python --version
   ```
   You should see something like `Python 3.11.x`

---

## STEP 2: Install Git

1. Go to https://git-scm.com/download/win
2. Download and run the installer (keep all defaults, just click Next repeatedly)
3. After install, open Command Prompt and type:
   ```
   git --version
   ```
   You should see something like `git version 2.x.x`

---

## STEP 3: Create a GitHub Account

1. Go to https://github.com
2. Click "Sign up" and create a free account
3. Verify your email address

---

## STEP 4: Create a New Repository on GitHub

1. Once logged in to GitHub, click the **+** icon (top right) → **New repository**
2. Fill in:
   - **Repository name:** `driveiq-interview`
   - **Description:** AI-Powered Automotive Recruitment Platform
   - **Visibility:** Public (required for free Streamlit Cloud deployment)
   - **Do NOT** check "Add a README" (your project already has one)
3. Click **Create repository**
4. Copy the URL shown (it will look like `https://github.com/YOUR_USERNAME/driveiq-interview.git`)

---

## STEP 5: Set Up Your Project Folder

1. Place all the DriveIQ project files in a folder, e.g. `C:\Users\YourName\driveiq-interview\`
2. The folder structure should look like this:
   ```
   driveiq-interview/
   ├── app.py
   ├── requirements.txt
   ├── README.md
   ├── .gitignore
   ├── .streamlit/
   │   └── config.toml        ← DO NOT add secrets.toml here (it's gitignored)
   ├── assets/
   │   └── style.css
   ├── components/
   │   ├── __init__.py
   │   ├── navbar.py
   │   └── ai_engine.py
   └── pages/
       ├── __init__.py
       ├── home.py
       ├── about.py
       ├── careers.py
       ├── apply.py
       ├── interview.py
       └── report.py
   ```

---

## STEP 6: Install Dependencies Locally

1. Open Command Prompt
2. Navigate to your project folder:
   ```
   cd C:\Users\YourName\driveiq-interview
   ```
3. Install all required packages:
   ```
   pip install -r requirements.txt
   ```
4. Wait for all packages to install (this may take 1–2 minutes)

---

## STEP 7: Test the App Locally

1. Still in Command Prompt (in your project folder), run:
   ```
   streamlit run app.py
   ```
2. Your browser will automatically open at `http://localhost:8501`
3. You should see the DriveIQ home page
4. To stop the app, press `Ctrl + C` in Command Prompt

> **Note:** For resume analysis and interview scoring to work locally, you need a Hugging Face token.
> Create a file at `.streamlit/secrets.toml` with:
> ```toml
> HF_TOKEN = "hf_your_token_here"
> ```
> Get your free token at: https://huggingface.co/settings/tokens

---

## STEP 8: Connect Your Folder to GitHub and Push Code

In Command Prompt (inside your project folder), run these commands one by one:

```bash
# Initialize git in your folder
git init

# Connect to your GitHub repository (replace YOUR_USERNAME)
git remote add origin https://github.com/YOUR_USERNAME/driveiq-interview.git

# Stage all your files
git add .

# Create your first commit
git commit -m "Initial commit: DriveIQ platform"

# Push to GitHub
git branch -M main
git push -u origin main
```

When prompted, enter your GitHub username and password (or personal access token).

> **GitHub now requires a Personal Access Token instead of password.**
> Go to: GitHub → Settings → Developer Settings → Personal Access Tokens → Tokens (classic) → Generate new token
> Give it "repo" scope and use that token as your password.

---

## STEP 9: Deploy on Streamlit Cloud

1. Go to https://share.streamlit.io
2. Click **Sign in with GitHub** and authorize Streamlit
3. Click **New app**
4. Fill in:
   - **Repository:** `YOUR_USERNAME/driveiq-interview`
   - **Branch:** `main`
   - **Main file path:** `app.py`
5. Click **Advanced settings** → go to **Secrets** tab
6. Paste this in the Secrets box:
   ```toml
   HF_TOKEN = "hf_your_actual_token_here"
   ```
   (Replace with your real Hugging Face token from https://huggingface.co/settings/tokens)
7. Click **Save** then click **Deploy!**
8. Wait 2–3 minutes while Streamlit installs packages and starts the app

---

## STEP 10: Find Your Public URL

After deployment completes, Streamlit will show a green "Your app is live!" message.

Your app URL will look like:
```
https://YOUR_USERNAME-driveiq-interview-app-XXXXX.streamlit.app
```

Copy and share this link — anyone in the world can now access your DriveIQ platform!

---

## STEP 11: Verify Everything Works

Open your public URL and test these features:

| Feature | How to Test |
|---------|------------|
| Home page | Should load with stats, feature cards, job listings |
| About page | Should show team members with updated names |
| Careers page | Should list jobs with filter controls |
| Apply page | Fill out form → upload resume → see AI analysis |
| Interview | Complete all 6 questions → see scores |
| Report card | Should show overall score, 5 dimensions, verdict |

---

## Troubleshooting

**App crashes on startup?**
- Check the Streamlit Cloud logs (click "Manage app" → "Logs")
- Most common issue: missing packages in `requirements.txt`

**Resume analysis not working?**
- Make sure your `HF_TOKEN` is correctly set in Streamlit Secrets
- Get a free token at https://huggingface.co/settings/tokens

**How to update the app after making changes?**
```bash
git add .
git commit -m "Your update description"
git push
```
Streamlit Cloud automatically redeploys when you push to GitHub.

**CSS not loading?**
- Make sure `assets/style.css` exists in your project folder and was pushed to GitHub

---

## Getting Your Hugging Face Free Token

1. Go to https://huggingface.co and create a free account
2. Go to https://huggingface.co/settings/tokens
3. Click **New token**
4. Give it a name (e.g., "driveiq") and select **Read** access
5. Copy the token (starts with `hf_`)
6. Paste it in your Streamlit Secrets as shown in Step 9

---

*Built with ❤️ by the DriveIQ Engineering Team*
