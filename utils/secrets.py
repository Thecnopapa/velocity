import os, sys, glob, subprocess, shutil


#print(os.environ)
secure_folder=os.path.join("..", "..", ".secure")

def add_secrets(file, var_files=[]):
    print(f" * Adding secrets to: {file}")
    assert file.endswith(".safe"), f"File ({file}) does not end with .safe"
    

    if type(var_files) is str:
        var_files=[var_files]
    
    unsafe_file = os.path.join(os.path.dirname(file), "."+os.path.basename(file).replace(".safe", ".unsafe"))
    
    #print(file, unsafe_file)
    
    shutil.copy(file, unsafe_file)
    #print(open(unsafe_file).read())

    var_paths = ["./replacements.txt"] + [os.path.join(secure_folder, v+".txt") for v in var_files]
       
    for var_file in var_paths:
        if not os.path.exists(var_file):
            print(f" * File ({var_path}) NOT found")
            continue
        for line in open(var_file).read().split("\n"):
            if "=" not in line:
                continue
            k, v = line.split("=")
            k, v = k.strip(), v.strip()
            cmd = f"sed -i 's/{k}/{v}/g' {unsafe_file}"
            #print(cmd)
            subprocess.run(cmd, shell=True, check=True)
    #print(open(unsafe_file).read())
    lf = file.replace(".safe", "")

    cmd = f"ln -sf {os.path.abspath(unsafe_file)} {lf}"
    #print(cmd)
    subprocess.run(cmd, shell=True, check=True)
       
    
def process_file_list(file, var_files=[]):
    files = [f.strip() for f in open(file).read().split("\n")]
    print(" * Processing files:")
    [print("   -", f) for f in files]


def process_dir(path=None, var_files=[]):
    
    if path is None:
        path = os.getcwd()
    print(f" * Processing all files in {path} with vars: {var_files}")
    files = glob.glob(os.path.join(path, "**/*.safe"), recursive=True)
    if len(files) == 0:
        print(" * No files found")
        return
    else:
        print(" * Files found:")
        [print("   -", f) for f in files]
        for file in files:
            add_secrets(file, var_files)



if __name__ == "__main__":
    #print(sys.argv)
    var_files = sys.argv[1:]

    process_dir(var_files=var_files)












