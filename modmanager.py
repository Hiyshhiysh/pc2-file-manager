from settings import settings
from pathlib import Path
import base64
import os
import sys
import shutil
import json
import xml.etree.ElementTree as xml_tree
import zipfile
import tempfile
import subprocess

def resource_path(rel_path):
    if getattr(sys, "frozen", False):
        # In onefile mode, current working directory is temp dir with extracted files
        return os.path.join(os.getcwd(), rel_path)
    else:
        # Normal Python or standalone mode
        return os.path.join(os.path.dirname(os.path.abspath(__file__)), rel_path)

def _get_ovldata_path() -> Path:
    #return settings["paths"]["ovl_data_path"]
    return Path(settings["paths"]["ovldata"])

def _get_mod_directories() -> list[Path]:
    ovl_data_path = _get_ovldata_path()
    return [
            f for f in ovl_data_path.iterdir()
            if f.is_dir() and not (f.name.startswith("Content") or f.name == "GameMain")
        ]

def get_mod_directory(mod_id) -> Path:

    ovl_data_path = _get_ovldata_path()
    return ovl_data_path / mod_id

def _encode_image(iconPath):
    with open(iconPath,"rb") as f:
        icon = f"data:image/png;base64,{base64.b64encode(f.read()).decode("ascii")}"
    return icon

def _get_manifest(mod_id):

    mod_directory = get_mod_directory(mod_id)

    enabledManifestPath = mod_directory / "Manifest.xml"
    disabledManifestPath = mod_directory / "_Manifest.xml"
    manifestPath = None

    try:

        if enabledManifestPath.exists():
            return enabledManifestPath
            manifestPath = enabledManifestPath
        elif disabledManifestPath.exists():
            return disabledManifestPath
        else:
            print("bork I")
            raise FileNotFoundError()

    except:

        return None



def install_mod(path):
    ovl_data_path = _get_ovldata_path()

    with zipfile.ZipFile(path,"r") as f:
        f.extractall(ovl_data_path)

def delete_mod(mod_id):

    mod_directory = get_mod_directory(mod_id)

    if mod_directory.exists():
        shutil.rmtree(mod_directory)

def set_mod_enabled(mod_id,enabled):
    
    mod_directory = get_mod_directory(mod_id)

    if not mod_directory:
        return 1
    
    manifest_path = _get_manifest(mod_id)

    if not manifest_path:
        return 1

    if enabled == (manifest_path.name == "Manifest.xml"): # already in desired state
        return 0
    
    manifest_path.rename( manifest_path.parent / ("Manifest.xml" if enabled else "_Manifest.xml") )

    return 0

def open_mod_folder(mod_id):
    mod_directory = get_mod_directory(mod_id)
    subprocess.Popen(f'explorer {mod_directory}')
        
    
def get_mod_list():
    result = []
    for modDir in _get_mod_directories():

        mod_id = modDir.name

        # title

        name = modDir.name.removeprefix("Mod_")

        try:
            with open(modDir / "info" / "title.txt") as f:
                name = f.read()
        except:
            pass

        # icon

        iconPath = modDir / "info" / "icon.png"
        if not iconPath.exists():
            iconPath = resource_path("static/mod_icon_placeholder.png")

        icon = _encode_image(iconPath)

        # manifest / mod state

        status = ""

        manifestPath = _get_manifest(mod_id)

        try:
            
            if not manifestPath:
                raise FileNotFoundError()
            
            status = "enabled" if manifestPath.name == "Manifest.xml" else "disabled"
            tree = xml_tree.parse(manifestPath)
            root = tree.getroot()
            if root.findtext("Name") != mod_id:
                print("bork II")
                raise ValueError()

        except:

            status = "broken"

        
        result.append({
            "id":mod_id,
            "name":name,
            "icon":icon,
            "status":status,
        })

    return result



def get_mod_info(mod_id):

    mod_directory = get_mod_directory(mod_id)
    
    name = mod_id

    try:
        with open(mod_directory / "info" / "title.txt") as f:
            name = f.read()
    except:
        pass

    description = ""

    try:
        with open(mod_directory / "info" / "description.md") as f:
            description = f.read()
    except:
        pass

    details = {}

    try:
        with open(mod_directory / "info" / "details.json") as f:
            details = json.load(f)
    except:
        pass

    iconPath = mod_directory / "info" / "icon.png"
    if not iconPath.exists():
        print(os.listdir())
        iconPath = resource_path("static/mod_icon_placeholder.png")

    icon = _encode_image(iconPath)


    status = ""

    enabledManifestPath = mod_directory / "Manifest.xml"
    disabledManifestPath = mod_directory / "_Manifest.xml"
    manifestPath = None

    try:

        if enabledManifestPath.exists():
            status = "enabled"
            manifestPath = enabledManifestPath
        elif disabledManifestPath.exists():
            status = "disabled"
            manifestPath = disabledManifestPath
        else:
            print("bork I")
            raise FileNotFoundError()
        
        tree = xml_tree.parse(manifestPath)
        root = tree.getroot()
        if root.findtext("Name") != mod_id:
            print("bork II")
            raise ValueError()

    except:

        status = "broken"

    print(status)

    return name, description, icon, details, status

def attempt_fix_mod(mod_id:Path):

    print("IM GONNA DO IT")

    ovl_data_path = _get_ovldata_path()
    mod_directory = ovl_data_path / mod_id

    # get manifest file and check intended mod id and folder

    try:
        xmlNames = {"Manifest.xml","_Manifest.xml"}

        manifestFile:Path = next((f for f in mod_directory.rglob("*.xml") if f.name in xmlNames),None)
        if not manifestFile:
            raise FileNotFoundError
        
        tree = xml_tree.parse(manifestFile)
        root = tree.getroot()
        
        intendedModFolder = manifestFile.parent
        intendedModId = root.findtext("Name")
    except:
        return 1, None
    
    print("did the thing")
    
    tmp_dir = Path(tempfile.mkdtemp())
    temp_subfolder = tmp_dir / intendedModId

    try:

        # move the intended mod folder to temp

        shutil.move(str(intendedModFolder), str(temp_subfolder))

        print("move 1 complete")

        if mod_directory.exists():
            shutil.rmtree(mod_directory)

        print("del complete")

        shutil.move(str(temp_subfolder), str(ovl_data_path / intendedModId))

        print("move 2 complete")

    except:
        return 2, None
    finally:
        shutil.rmtree(tmp_dir,ignore_errors=True)

    return 0, intendedModId