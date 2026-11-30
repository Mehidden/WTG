@echo off
echo installing packages(this WILL take a while on first run)
pip install pillow > nul
pip install numpy > nul
cls
echo running
python create_image.py
timeout -1