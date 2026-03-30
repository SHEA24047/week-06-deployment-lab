# Week 06 Lab: Quick Start Guide
## Getting Your Deployment Lab Running

This guide gets you started immediately. For comprehensive information, see the [DEPLOYMENT_PLAYBOOK.md](DEPLOYMENT_PLAYBOOK.md).

---

## ⚡ 5-Minute Local Setup

### Step 1: Navigate to Project
```powershell
cd "c:\Users\AvishekBhattarai(SHE\Downloads\New folder"
```

### Step 2: Activate Virtual Environment
```powershell
.\.venv\Scripts\Activate.ps1
# If this fails, use: .\.venv\Scripts\activate.bat
```

### Step 3: Install Dependencies
```powershell
pip install -r requirements.txt
```

### Step 4: Run Flask App
```powershell
python app.py
```

**Expected output:**
```
* Serving Flask app 'app'
* Running on http://127.0.0.1:5000
* Press CTRL+C to quit
```

### Step 5: Test in Browser
- Visit: `http://localhost:5000`
- See homepage? ✓ Success!

---

## 🧪 Verify All Routes Work

Open these URLs in your browser:

| URL | Expected |
|-----|----------|
| `http://localhost:5000/` | Homepage loads |
| `http://localhost:5000/about` | About page displays |
| `http://localhost:5000/tasks` | Task list page |
| `http://localhost:5000/status` | JSON response |
| `http://localhost:5000/api/health` | JSON with health check |
| `http://localhost:5000/notfound` | 404 error page |

✓ All working? Ready to deploy!

---

## 📋 Pre-Deployment Checklist

Before you deploy to PythonAnywhere:

- [ ] App runs locally without errors
- [ ] All routes tested
- [ ] No errors in console
- [ ] Git repository is clean
  - [ ] `__pycache__/` folders removed
  - [ ] Virtual environment NOT committed
  - [ ] All changes committed

**Not sure about Git?**
```powershell
git add .
git commit -m "Week 06 deployment lab initial setup"
git push origin main
```

---

## 🚀 Deploy to PythonAnywhere

### Account Setup (Do Once)
1. Go to: https://www.pythonanywhere.com
2. Sign up for free account
3. Verify your email
4. Note your username

### Application Deployment
1. Create web app in PythonAnywhere
2. Choose "Flask" framework
3. Select Python 3.11
4. Clone your repository or upload files
5. Install dependencies with: `pip install -r requirements.txt`
6. Configure WSGI file (see full guide below)
7. Click "Reload" button
8. Test your live URL!

### WSGI File (MOST IMPORTANT STEP)

**Location:** Find it under Web > Code section

**Replace with:**
```python
import sys
import os

# YOUR CHANGE: Replace with your PythonAnywhere username
project_home = '/home/YOUR_USERNAME/YOUR_REPO_NAME'

if project_home not in sys.path:
    sys.path.insert(0, project_home)

activate_this = os.path.join(project_home, 'venv', 'bin', 'activate_this.py')
with open(activate_this) as file_:
    exec(file_.read(), {'__file__': activate_this})

from app import app as application
```

**Critical:** Replace `YOUR_USERNAME` and `YOUR_REPO_NAME` with actual values.

---

## 🐛 Something Broke?

### Can't Access URL?
1. Go to PythonAnywhere "Web" tab
2. Click green "Reload" button
3. Wait 30 seconds
4. Try again

### Python Error?
1. Check error log: PythonAnywhere > Logs
2. Read the error message
3. Fix locally, commit, push, pull, reload

### Still Stuck?
See [DEBUGGING_GUIDE.md](DEBUGGING_GUIDE.md) for detailed troubleshooting.

---

## 📚 Full Documentation

- **[README.md](README.md)** - Project overview
- **[DEPLOYMENT_PLAYBOOK.md](DEPLOYMENT_PLAYBOOK.md)** - Step-by-step deployment (MAIN GUIDE)
- **[DEBUGGING_GUIDE.md](DEBUGGING_GUIDE.md)** - Troubleshooting common errors
- **[TEAM_DEPLOYMENT_LOG.md](TEAM_DEPLOYMENT_LOG.md)** - Track team progress

---

## 👥 Team Roles

Assign these to team members:

1. **Local Testing** - Verify all routes work locally
2. **Repository Manager** - Clean code, commit, push
3. **PythonAnywhere Admin** - Set up account
4. **WSGI Config** - Edit WSGI file correctly
5. **Verification** - Test live site, check logs

**Important:** Each team member should perform at least one deployment step.

---

## 📞 Quick Reference Commands

```powershell
# Activate environment
.\.venv\Scripts\Activate.ps1

# Install packages
pip install -r requirements.txt

# Run app locally
python app.py

# Test import
python -c "from app import app; print('OK')"
```

---

## ✅ Know You're Ready When

- [ ] App runs locally: `python app.py` works
- [ ] All routes tested in browser
- [ ] No Python errors in console
- [ ] Code committed to Git
- [ ] WSGI file correctly configured
- [ ] Web app reloaded on PythonAnywhere
- [ ] Live site is accessible
- [ ] All team members participated

---

## 🎯 Lab Goals

By the end, your team will have:
1. ✓ A live, working Flask application
2. ✓ Deployed to a public hosting environment
3. ✓ Successfully iterated through multiple deployment cycles
4. ✓ Documented the complete process
5. ✓ Distributed deployment knowledge across team

---

**Status:** Ready for deployment  
**Time to First Deploy:** ~30 minutes  
**Time for Full Lab:** ~2-3 hours

**Start with:** [DEPLOYMENT_PLAYBOOK.md](DEPLOYMENT_PLAYBOOK.md)
