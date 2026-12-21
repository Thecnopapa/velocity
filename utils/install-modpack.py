import os, sys, json, shutil, glob, subprocess


UPDATE=True
MOD_FOLDER=os.environ["MOD_FOLDER"]
os.makedirs(MOD_FOLDER, exist_ok=True)

pack_path = sys.argv[1]


print(f" * Installing ModPack form: {pack_path}")

assert os.path.exists(pack_path), f"File not found: {pack_path}"


EXTRACT_FOLDER=".extracted_modpacks"
MODPACK_FOLDER=".modpacks"
DOWNLOAD_FOLDER=".downloads"

os.makedirs(EXTRACT_FOLDER, exist_ok=True)
os.makedirs(MODPACK_FOLDER, exist_ok=True)
os.makedirs(DOWNLOAD_FOLDER, exist_ok=True)

def clean_name(name):
    return name.replace(" ", "_").replace("%20","_").replace("'", "").replace("%27","").replace("(", "-").replace(")", "-").replace("[", "-").replace("]", "-")


pack_name = clean_name(os.path.basename(pack_path))
pack_name = ".".join([s for s in pack_name.split(".")[:-1]])

print(f" * Pack Name: {pack_name}")
zip_path = os.path.join(MODPACK_FOLDER, pack_name)
if not os.path.exists(zip_path) or UPDATE :
    print(" * Copying modpack...")
    shutil.copy(pack_path, zip_path)
else:
    print(" * Modpack already copied!")
print(f" * ModPack stored in: {zip_path}")

extracted_folder = os.path.join(EXTRACT_FOLDER, pack_name)
os.makedirs(extracted_folder, exist_ok=True)


subprocess.run(f"unzip -ue -d {extracted_folder} {zip_path}", shell=True, check=True)
print(f" * ModPack extracted to: {extracted_folder}")

index_path = os.path.join(extracted_folder, "modrinth.index.json")

data = json.load(open(index_path))

name = data["name"]
version = data["versionId"]
files = [f for f in data["files"] if not f["path"].endswith(".disabled")]
n_files = len(files)
server_files = [f for f in files if f["env"]["server"] != "unsupported"]

server_n_files = len(server_files)
client_n_files = sum([1 for m in files if m["env"]["client"] != "unsupported"])

print(f" * ModPack: {name} v{version} with {n_files} files")
print(f" * Server side: {server_n_files} files")
print(f" * Client side: {client_n_files} files")


print(f" * Cleaning mod folder: {MOD_FOLDER}...")

subprocess.run(f"rm -r {MOD_FOLDER}", shell=True, check=True)
os.makedirs(MOD_FOLDER, exist_ok=True)

print(f" * Downloading {server_n_files}  files...")

for n, file in enumerate(server_files):
    file_comps = file["path"].split("/")
    modname = clean_name(file_comps[-1]).lower()
    folder = os.path.join(*file_comps[:-1])
    print(f"[{n}] {modname}")
    download_path = os.path.join(DOWNLOAD_FOLDER, modname)
    if os.path.exists(download_path):
        print(f"[{n}] Already downloaded!")
    else:
        ok = False
        for un, url in enumerate(file["downloads"]):
            print(f"[{n}] Trying URL ({un}): {url}")
            try:
                subprocess.run(f'curl -o {download_path} "{url}"', shell=True, check=True)
                ok=True
                break

            except subprocess.CalledProcessError as e:
                print(f"[{n}] {e}")
                continue

        assert ok, f"Failed to download mod: {modname}"
    
    target_path = os.path.join(folder, modname)
    print(f"[{n}] Soft-linking to {folder}")
    subprocess.run(f"ln -sf {os.path.realpath(download_path)} {target_path}", shell=True, check=True)
    print(f"[{n}] Done!")
    print()
print(f" * Successfully installed: {name} v{version}")
