# Deployment Playbook
## Week 06 Lab: Developing Deployment Capability

**Last Updated:** March 30, 2026  
**Status:** Complete  
**Application:** Week 06 Deployment Lab Flask Application

---

## Table of Contents
1. [Quick Reference](#quick-reference)
2. [Pre-Deployment Checklist](#pre-deployment-checklist)
3. [Local Setup](#local-setup)
4. [PythonAnywhere Deployment](#pythonanywhere-deployment)
5. [Post-Deployment Verification](#post-deployment-verification)
6. [Troubleshooting](#troubleshooting)
7. [Update Workflow](#update-workflow)
8. [Team Responsibilities](#team-responsibilities)

---

## Quick Reference

### Command Cheatsheet
```bash
# Local development
python -m venv venv
source venv/Scripts/activate  # Windows
pip install -r requirements.txt
python app.py

# Check application status
curl http://localhost:5000/api/health

# Test specific routes
curl http://localhost:5000/
curl http://localhost:5000/tasks
curl http://localhost:5000/status
```

---

## Pre-Deployment Checklist

All items must be verified BEFORE attempting deployment:

### Code Quality
- [ ] Application runs locally without errors
- [ ] Homepage (/) loads successfully
- [ ] At least 2 additional routes tested
- [ ] All HTML templates render correctly
- [ ] No Python runtime errors in logs

### Repository Cleanliness
- [ ] No unnecessary files in repository
  - [ ] Remove: `__pycache__/`
  - [ ] Remove: `.pyc` files
  - [ ] Remove: `venv/` folder
  - [ ] Remove: `.env` files with secrets
- [ ] `requirements.txt` is complete and up-to-date
- [ ] `.gitignore` file excludes local directories
- [ ] Project structure is organized

### Git Commit
- [ ] All changes staged and committed
- [ ] Commit message is descriptive
- [ ] Repository is clean (no unstaged changes)
- [ ] Latest commit is stable

---

## Local Setup

### Step 1: Prepare Repository

**Goal:** Ensure your local application works perfectly before deployment

```bash
# Navigate to project directory
cd c:\Users\AvishekBhattarai(SHE\Downloads\New folder

# Create Python virtual environment
python -m venv venv

# Activate virtual environment
# On Windows Command Prompt:
venv\Scripts\activate
# On Windows PowerShell:
venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt
```

**Expected Output:**
```
Successfully installed Flask-3.0.0 Werkzeug-3.0.1 click-8.1.7 ...
```

### Step 2: Run Application Locally

```bash
# Start Flask development server
python app.py
```

**Expected Output:**
```
* Serving Flask app 'app'
* Running on http://127.0.0.1:5000
* Press CTRL+C to quit
```

### Step 3: Verify Routes

Test each route in your browser or using curl:

| Route | Expected Status | Test Method |
|-------|-----------------|-------------|
| `http://localhost:5000/` | 200 OK | Homepage loads |
| `http://localhost:5000/about` | 200 OK | About page displays |
| `http://localhost:5000/tasks` | 200 OK | Task list loads |
| `http://localhost:5000/status` | 200 OK | JSON status returned |
| `http://localhost:5000/api/health` | 200 OK | Health check returns JSON |
| `http://localhost:5000/nonexistent` | 404 | Error page displays |

### Step 4: Test API Endpoints

```bash
# Using curl (Windows PowerShell):
Invoke-WebRequest -Uri "http://localhost:5000/api/health" -Method GET
Invoke-WebRequest -Uri "http://localhost:5000/status" -Method GET

# Add a task
$body = @{ title = "Test Task" } | ConvertTo-Json
Invoke-WebRequest -Uri "http://localhost:5000/tasks/add" -Method POST -Body $body -ContentType "application/json"
```

---

## PythonAnywhere Deployment

### Step 1: Create PythonAnywhere Account

1. Go to https://www.pythonanywhere.com
2. Click "Pricing" or "Sign up"
3. Choose free tier or paid plan
4. Complete registration
5. Verify email address

### Step 2: Create Web Application

1. Login to PythonAnywhere
2. Click "Web" in the toolbar
3. Click "Add a new web app"
4. Choose domain name (e.g., `yourusername.pythonanywhere.com`)
5. Select "Flask" framework
6. Select Python 3.11 (or latest available)
7. Complete setup wizard

### Step 3: Clone Repository

In PythonAnywhere Console:

```bash
# Navigate to home directory
cd ~

# Clone your repository
git clone https://github.com/YOUR-USERNAME/YOUR-REPO-NAME.git

# Navigate to project
cd YOUR-REPO-NAME
```

**Alternative (if not using Git):**
- Use PythonAnywhere's file upload interface
- Upload all project files
- Create folder structure manually

### Step 4: Create Virtual Environment

```bash
# In PythonAnywhere Bash console
cd ~/YOUR-REPO-NAME
python3.11 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Step 5: Configure WSGI File

**Important:** This is the MOST COMMON source of deployment errors

1. In PythonAnywhere, go to "Web" tab
2. Under "Code section", find "WSGI configuration file"
3. Click the link to edit the file
4. Replace the content with:

```python
# WSGI configuration file for PythonAnywhere
import sys
import os

# Add your project to the path
project_home = '/home/yourusername/YOUR-REPO-NAME'
if project_home not in sys.path:
    sys.path.insert(0, project_home)

# Activate virtual environment
activate_this = os.path.join(project_home, 'venv', 'bin', 'activate_this.py')
with open(activate_this) as file_:
    exec(file_.read(), {'__file__': activate_this})

# Import Flask app
from app import app as application
```

**Critical Points:**
- Replace `yourusername` with your PythonAnywhere username
- Replace `YOUR-REPO-NAME` with your repository name
- The variable MUST be named `application`
- Check paths are absolute, not relative

### Step 6: Set Permissions

```bash
# In PythonAnywhere Bash console
cd ~/YOUR-REPO-NAME
chmod 755 .
chmod 755 templates/
```

### Step 7: Reload Web Application

1. Go to PythonAnywhere "Web" tab
2. Click the green "Reload" button
3. Wait 30 seconds for reload

---

## Post-Deployment Verification

### Step 1: Access Live Application

1. Go to your PythonAnywhere URL: `https://yourusername.pythonanywhere.com`
2. Verify homepage loads
3. Check page styling and fonts load correctly

### Step 2: Test All Routes

Visit each route in your browser:
- Homepage: `/`
- About page: `/about`
- Tasks: `/tasks`
- Status API: `/status`
- Health check: `/api/health`
- 404 test: `/nonexistent`

### Step 3: Verify API Endpoints

Using your browser or curl:
```bash
# Check health endpoint
https://yourusername.pythonanywhere.com/api/health

# Check status endpoint
https://yourusername.pythonanywhere.com/status
```

### Step 4: Test Forms and Interactions

1. Navigate to `/tasks`
2. Add a new task using the form
3. Verify task is added to the list
4. Refresh page to confirm persistence

### Step 5: Check Server Logs

1. In PythonAnywhere, click "Logs" or "Consoles"
2. Review "Web app error log"
3. Look for any Python errors or exceptions
4. Check "Server log" for HTTP errors

**Expected Log Entry:**
```
yourusername -- 30/Mar/2026 10:30:45 "GET / HTTP/1.1" 200
yourusername -- 30/Mar/2026 10:30:46 "GET /about HTTP/1.1" 200
```

---

## Troubleshooting

### Problem: "Endpoint does not respond to requests"

**Cause:** WSGI file configuration error  
**Solution:**
1. Check WSGI file path is correct
2. Verify virtual environment path
3. Ensure Flask app is imported as `application`
4. Check syntax errors in WSGI file
5. Reload web app

```bash
# Verify Flask import
cd ~/YOUR-REPO-NAME
source venv/bin/activate
python -c "from app import app; print('App imported successfully')"
```

### Problem: "No module named 'flask'"

**Cause:** Dependencies not installed  
**Solution:**
```bash
# Reinstall dependencies
source ~/YOUR-REPO-NAME/venv/bin/activate
pip install -r requirements.txt --force-reinstall
```

### Problem: "ModuleNotFoundError: No module named 'app'"

**Cause:** Project path not in sys.path or wrong directory  
**Solution:**
1. Verify project path in WSGI file (should be `/home/yourusername/YOUR-REPO-NAME`)
2. Confirm `app.py` exists in that directory
3. Add correct path to WSGI file

### Problem: Templates not rendering / Static files missing

**Cause:** Path issues in Flask app configuration  
**Solution:**
```python
# Verify in app.py
app = Flask(__name__)  # This uses current directory for templates/static
# Ensure templates/ folder exists
```

### Problem: "502 Bad Gateway" error

**Cause:** Server crashed or process not responding  
**Solution:**
1. Check error logs: PythonAnywhere "Logs" section
2. Reload web application
3. Check for syntax errors in app.py
4. Verify routes are correct

### Problem: CSS/JavaScript not loading

**Cause:** Static files not configured  
**Solution:**
- Verify URLs use correct paths
- Ensure static/ folder exists
- Add static file routes to Flask app

---

## Update Workflow

### When You Need to Deploy Changes

1. **Make Code Changes Locally**
   ```bash
   # Edit files
   python app.py  # Test locally first
   ```

2. **Commit to Git**
   ```bash
   git add .
   git commit -m "Describe your changes"
   git push origin main
   ```

3. **Pull Changes on PythonAnywhere**
   ```bash
   cd ~/YOUR-REPO-NAME
   git pull origin main
   ```

4. **If Dependencies Changed**
   ```bash
   source venv/bin/activate
   pip install -r requirements.txt
   ```

5. **Reload Web Application**
   - Go to PythonAnywhere "Web" tab
   - Click green "Reload" button
   - Wait 30 seconds

6. **Verify Changes Live**
   - Visit your application URL
   - Test modified features
   - Check logs for errors

---

## Team Responsibilities

### Deployment Process Distribution

| Step | Owner | Verification |
|------|-------|--------------|
| 1. Local testing | Team A | Routes verified |
| 2. Repository cleaning | Team B | No extra files |
| 3. PythonAnywhere account | Team C | Account active |
| 4. Repository clone | Team D | Files uploaded |
| 5. Dependency install | Team E | pip install works |
| 6. WSGI configuration | Team A | File correct |
| 7. Application reload | Team B | Green checkmark |
| 8. Route verification | Team C | All paths work |
| 9. Log review | Team D | No errors |
| 10. Documentation | Team E | Playbook updated |

### Knowledge Requirements

All team members must be able to:
- [ ] Explain what WSGI is and why it's needed
- [ ] Describe the deployment process from start to finish
- [ ] Identify and resolve common deployment errors
- [ ] Access and interpret server logs
- [ ] Perform a complete redeployment independently

### Iteration Exercise

Complete these deployment iterations:

1. **Iteration 1:** Deploy initial version
   - [ ] Application live
   - [ ] All routes working
   - [ ] No errors in logs

2. **Iteration 2:** Add new route
   - [ ] New route added locally
   - [ ] Code committed and pushed
   - [ ] Changes visible live after reload

3. **Iteration 3:** Modify template
   - [ ] Template edited
   - [ ] Styling updated
   - [ ] Changes live after reload

4. **Iteration 4:** Add and fix bug
   - [ ] Intentional bug introduced
   - [ ] Bug reproduced locally
   - [ ] Bug identified in logs
   - [ ] Fix deployed
   - [ ] Verified live

5. **Iteration 5:** Database/Data enhancement
   - [ ] New feature deployed
   - [ ] Data persistence works
   - [ ] All tests pass

---

## Common Success Indicators

✓ Application loads within 2 seconds  
✓ All routes respond with appropriate status codes  
✓ Forms process successfully  
✓ No errors in server logs  
✓ CSS and images load correctly  
✓ Team can redeploy without guidance  
✓ Documentation is complete and accurate

---

## Key Takeaways

1. **Deployment is infrastructure, not complexity** - Most errors are configuration
2. **WSGI is the bridge** - Flask development → Production servers
3. **Logs are your friend** - Always check logs before assuming problems
4. **Iterate quickly** - Fail fast, fix fast, redeploy fast
5. **Team knowledge dispersal** - Each member owns part of deployment
6. **Documentation saves time** - Write as you go, not after

---

## Additional Resources

- Flask Documentation: https://flask.palletsprojects.com/
- PythonAnywhere Help: https://www.pythonanywhere.com/help/
- WSGI Standard: https://wsgi.readthedocs.io/
- Deployment Best Practices: https://12factor.net/

---

**Document Status:** Ready for deployment  
**Last Verified:** March 30, 2026  
**Next Review:** After first iteration
