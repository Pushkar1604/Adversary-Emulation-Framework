Adversary Emulation Framework (LAB ONLY)
---------------------------------------
Simple scaffold to emulate selected techniques for detection testing. Use in test labs only.


Installation:
---------------------------------------

python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

python emulate.py --action create_persistence --target /tmp/persist_marker
