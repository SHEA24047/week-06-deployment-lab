# Week 06 Deployment Lab Application

> **Building Your Team's Delivery Capability**

A complete Flask application designed to teach professional software deployment practices. This project serves as a hands-on learning tool for deploying web applications to production environments.

## 🎯 Project Overview

This application is part of **Week 06: Developing Deployment Capability** lab. The core objective is not to build a sophisticated system, but to ensure your team can confidently move code from local development to a publicly accessible application.

### Learning Outcomes

By completing this lab, your team will:
- ✅ Deploy a Flask application to a live environment
- ✅ Test application functionality in production
- ✅ Debug and iterate through deployment cycles
- ✅ Build distributed team deployment knowledge
- ✅ Document repeatable deployment processes

## 📋 What's Included

### Application Features
- **Flask Web Framework** - Python-based web application
- **Dynamic Routes** - Multiple pages and API endpoints
- **Task Management** - Simple task tracking system
- **Status Monitoring** - Health check and status endpoints
- **Error Handling** - Custom 404 and 500 error pages
- **Responsive Design** - Mobile-friendly interface

### Project Structure

```
.
├── app.py                      # Main Flask application
├── requirements.txt            # Python dependencies
├── DEPLOYMENT_PLAYBOOK.md      # Complete deployment guide
├── TEAM_DEPLOYMENT_LOG.md      # Team participation record
├── README.md                   # This file
│
├── templates/                  # HTML templates
│   ├── base.html              # Base template
│   ├── index.html             # Homepage
│   ├── about.html             # About page
│   ├── tasks.html             # Task management
│   ├── 404.html               # Not found error
│   └── 500.html               # Server error
│
└── venv/                       # Virtual environment (gitignored)
```

## 🚀 Quick Start

### Local Setup

```bash
# 1. Clone or download this repository
cd path-to-project

# 2. Create virtual environment
python -m venv venv
source venv/Scripts/activate  # On Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run application
python app.py

# 5. Open in browser
# Visit: http://localhost:5000
```

### Verify Installation

```bash
# Test homepage
curl http://localhost:5000/

# Test health check
curl http://localhost:5000/api/health

# Test status endpoint
curl http://localhost:5000/status
```

## 📚 Routes & Endpoints

### Web Routes (HTML)

| Route | Method | Purpose |
|-------|--------|---------|
| `/` | GET | Homepage |
| `/about` | GET | Project information |
| `/tasks` | GET | Task management interface |

### API Endpoints (JSON)

| Endpoint | Method | Purpose | Returns |
|----------|--------|---------|---------|
| `/status` | GET | Application status | JSON |
| `/api/health` | GET | Health check | JSON |
| `/tasks/add` | POST | Add new task | JSON |

## 🔧 Technology Stack

- **Backend:** Flask 3.0.0 (Python web framework)
- **Frontend:** HTML5, CSS3, JavaScript
- **Hosting:** PythonAnywhere (recommended)
- **Version Control:** Git

## 📦 Dependencies

All dependencies are listed in `requirements.txt`:

```
Flask==3.0.0
Werkzeug==3.0.1
click==8.1.7
itsdangerous==2.1.2
Jinja2==3.1.2
MarkupSafe==2.1.3
```

## 🌐 Deployment Steps

### For Detailed Deployment Instructions

**→ See [DEPLOYMENT_PLAYBOOK.md](DEPLOYMENT_PLAYBOOK.md)**

Quick summary:
1. **Verify local** - Test app works locally
2. **Prepare repository** - Clean code and commit
3. **Set up PythonAnywhere** - Create account and web app
4. **Clone/upload** - Get code on hosting
5. **Install dependencies** - pip install -r requirements.txt
6. **Configure WSGI** - Point to Flask app
7. **Reload** - Activate deployment
8. **Verify** - Test all routes live

## 🐛 Common Issues

### "Endpoint does not respond"
- Check WSGI configuration file
- Verify paths in WSGI file
- Look at error logs

### "No module named 'flask'"
- Activate virtual environment
- Reinstall requirements: `pip install -r requirements.txt`

### "Templates not found"
- Verify `templates/` folder exists in project root
- Check paths in Flask app initialization

**→ For complete troubleshooting, see [DEPLOYMENT_PLAYBOOK.md](DEPLOYMENT_PLAYBOOK.md#troubleshooting)**

## 👥 Team Deployment Guide

This project is designed for team collaboration. See [TEAM_DEPLOYMENT_LOG.md](TEAM_DEPLOYMENT_LOG.md) for:
- Team member assignments
- Deployment role distribution
- Knowledge verification checklist
- Iteration exercise tracking

## 📚 Learning Resources

- [Flask Official Documentation](https://flask.palletsprojects.com/)
- [PythonAnywhere Help Center](https://www.pythonanywhere.com/help/)
- [WSGI Standard](https://wsgi.readthedocs.io/)
- [12 Factor App Methodology](https://12factor.net/)

## ✅ Submission Checklist

For successful completion of this lab, ensure:

- [ ] Application deployed to PythonAnywhere
- [ ] Live URL is accessible and functional
- [ ] All routes respond correctly
- [ ] Deployment Playbook is documented
- [ ] Team Deployment Log shows all members participated
- [ ] At least 3-5 successful iterations completed
- [ ] Error logs reviewed and documented
- [ ] All team members can explain deployment process

## 📝 Iteration Exercise

Your team will complete multiple controlled deployments:

1. **Deploy Initial Version** - Get baseline working
2. **Add New Route** - Deploy feature addition
3. **Modify Template** - Update UI and redeploy
4. **Introduce & Fix Bug** - Debug in production
5. **Enhance Functionality** - Deploy improvements

Track progress in [TEAM_DEPLOYMENT_LOG.md](TEAM_DEPLOYMENT_LOG.md).

## 🎓 Key Takeaways

By the end of this lab:
- **Deployment is learnable** - It's infrastructure, not magic
- **Configuration matters** - WSGI file is crucial
- **Logs are essential** - Always check them
- **Iteration builds confidence** - Fail fast, fix fast
- **Team knowledge matters** - Distribute responsibility

## 📞 Support

If you encounter issues:
1. Check [DEPLOYMENT_PLAYBOOK.md](DEPLOYMENT_PLAYBOOK.md) troubleshooting section
2. Review PythonAnywhere error logs
3. Verify all paths and configurations
4. Test locally before deploying

## 📄 License

This educational project is provided for learning purposes as part of Week 06 curriculum.

---

**Status:** Ready for deployment  
**Created:** March 30, 2026  
**Last Updated:** March 30, 2026

**Next Steps:** Follow the [Deployment Playbook](DEPLOYMENT_PLAYBOOK.md) to deploy this application.
