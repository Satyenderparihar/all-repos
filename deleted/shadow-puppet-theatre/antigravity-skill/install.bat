@echo off
echo Installing Shadow Puppet Theatre (antigravity-skill)...
python build.py vertical
python build.py player
npm install --no-save puppeteer-core
echo Ready! Run: node render.mjs render
pause
