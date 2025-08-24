import os, shutil, glob

BASE = "module1practise"
MAP = {
    "notebooks": (".ipynb",),
    "data": (".csv", ".tsv", ".xlsx", ".xls", ".json", ".parquet"),
    "images": (".png", ".jpg", ".jpeg", ".gif", ".svg"),
    "scripts": (".py",),
}

# make sure folders exist
for d in MAP.keys():
    os.makedirs(os.path.join(BASE, d), exist_ok=True)

# move files from project root into module1practise/*
root = os.getcwd()
for path in glob.glob("*"):
    if path.startswith("module1practise"):  # skip target
        continue
    if os.path.isdir(path):                 # skip folders (you can move later if needed)
        continue
    ext = os.path.splitext(path)[1].lower()
    for folder, exts in MAP.items():
        if ext in exts:
            dst = os.path.join(BASE, folder, os.path.basename(path))
            # avoid overwrite
            if os.path.exists(dst):
                name, e = os.path.splitext(dst)
                i = 1
                while os.path.exists(f"{name}_{i}{e}"):
                    i += 1
                dst = f"{name}_{i}{e}"
            shutil.move(path, dst)
            break

print("Files organized inside module1practise/.")
