# To remove venv completely
deactivate
rm -rf .venv

# To activate
py -3.13 -m venv .venv
source .venv/Scripts/activate
python --version 
# check python version 3.11 - 3.13 (open-gopro)
python -m pip install --upgrade pip
pip install -r requirements.txt


gopro-webcam
gopro-photo

last_serial_number=846