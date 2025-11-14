#!/usr/bin/env python3
"""
AI News Monitor - Railway.app Deployment Script
Optimized for Railway platform deployment
"""

import os
import sys
from pathlib import Path

def setup_railway_deployment():
    """Setup files for Railway.app deployment"""
    
    # Create Railway-specific requirements
    railway_requirements = """crewai>=0.28.8
crewai-tools>=0.1.6
requests>=2.31.0
beautifulsoup4>=4.12.0
feedparser>=6.0.10
python-dateutil>=2.8.2
schedule>=1.2.0
loguru>=0.7.0
pandas>=2.0.0
arxiv>=1.4.0
"""
    
    with open('requirements.txt', 'w') as f:
        f.write(railway_requirements)
    
    # Create Railway start script
    railway_start = """#!/bin/bash
echo "🤖 Starting AI News Monitor on Railway..."
python3 main.py schedule
"""
    
    with open('start.sh', 'w') as f:
        f.write(railway_start)
    
    os.chmod('start.sh', 0o755)
    
    # Create .gitignore for Railway
    gitignore = """__pycache__/
*.pyc
*.pyo
*.pyd
.Python
*.so
.coverage
.coverage.*
.cache
nosetests.xml
coverage.xml
*.cover
*.log
.git
.mypy_cache
.pytest_cache
.hypothesis
venv/
.venv/
.env
"""
    
    with open('.gitignore', 'w') as f:
        f.write(gitignore)
    
    print("✅ Railway deployment files created!")
    print("📝 Next steps:")
    print("1. Create GitHub repository")
    print("2. Push code to GitHub")
    print("3. Connect to Railway.app")
    print("4. Set environment variables")

if __name__ == "__main__":
    setup_railway_deployment()