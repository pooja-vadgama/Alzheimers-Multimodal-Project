
import os
import nibabel as nib

base = input("Enter OASIS_2 dataset folder path: ").strip().strip('"')

if not os.path.isdir(base):
    print("Dataset folder not found!")
    exit()

mri_file = None

for root, dirs, files in os.walk(base):
    if os.path.basename(root) == "RAW":
        for file in files:
            if file.lower().endswith(".hdr"):
                mri_file = os.path.join(root, file)
                break

    if mri_file:
        break

if mri_file:
    print("Loading MRI:", os.path.basename(mri_file))

    img = nib.load(mri_file)

    print("MRI Shape:", img.shape)
    print("Data Type:", img.get_data_dtype())
    print("MRI loaded successfully!")
else:
    print("No MRI file found!")
