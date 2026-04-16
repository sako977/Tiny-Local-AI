# Tiny Local AI

Fully local semantic AI trained only on your files.


#How to install
pip install --upgrade pip
pip install scikit-learn numpy pyinstaller


#Rebuild the EXE 
python -m PyInstaller --onefile --clean --add-data "files;files" agent.py
