
import os
import nibabel as nib

folder = r"G:\pooja\Alzheimer_Project\Week_01_Dataset\OASIS_2\OAS2_RAW_PART1\OAS2_0001_MR1\RAW"

for file in os.listdir(folder):
    if file.lower().endswith(".hdr"):
        path = os.path.join(folder, file)

        print("Loading MRI:", file)

        img = nib.load(path)

        print("MRI Shape:", img.shape)
        print("Data Type:", img.get_data_dtype())
        print("MRI loaded successfully!")

        break
