from pathlib import Path

#namukk oru 'email'folder undakkunathu eganeanennunokkam

Path = Path("emails")
if not Path.exists():
    Path.mkdir()
    print("folder'email'creat!")
else:
    print("folder already exsist.")   
