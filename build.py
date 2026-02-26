import os
import PyInstaller.__main__
import shutil


version = "145 MSIX build 3"


print("\nBuilding Dashboard...")
PyInstaller.__main__.run([
    'manager.py',
    '-i=assets/icon.ico',
    '-w',
    '-y',
    '-n=GWSL',
])


print("\nBuilding Service...")
PyInstaller.__main__.run([
    'main.py',
    '-i=assets/icon.ico',
    '-w',
    '-y',
    '-n=GWSL_service',
    '--hidden-import=pkg_resources',
    '--hidden-import=infi.systray',
])


print(f"\nCreating dist/GWSL_{version}")
try:
    os.mkdir(f"dist/GWSL_{version}")
except:
    print("Deleting Old Build")
    shutil.rmtree(f"dist/GWSL_{version}")
    os.mkdir(f"dist/GWSL_{version}")

print("Merging: Dashboard...")
shutil.copytree("dist/GWSL/", f"dist/GWSL_{version}/", dirs_exist_ok=True)

print("Merging: Service...")
shutil.copytree("dist/GWSL_service/", f"dist/GWSL_{version}/", dirs_exist_ok=True)

internal_dir = f"dist/GWSL_{version}/_internal"
if not os.path.isdir(internal_dir):
    internal_dir = f"dist/GWSL_{version}"

print(f"Merging: assets (into {internal_dir})...")
shutil.copytree("assets", f"{internal_dir}/assets")

runtime_folders = ["locale", "PULSE", "PUTTY", "VCXSRV"]
for folder in runtime_folders:
    print("Merging:", folder)
    shutil.copytree(folder, f"dist/GWSL_{version}/" + str(folder))

