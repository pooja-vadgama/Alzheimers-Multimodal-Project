
import os
import nibabel as nib
import pandas as pd

base = input("Enter OASIS_2 dataset folder path: ").strip().strip('"')

if not os.path.isdir(base):
    print("Dataset folder not found!")
    exit()

records = []
total_hdr = 0
total_img = 0
complete_pairs = 0

for root, dirs, files in os.walk(base):
    if os.path.basename(root) != "RAW":
        continue

    hdr_files = [f for f in files if f.lower().endswith(".hdr")]
    img_files = [f for f in files if f.lower().endswith(".img")]

    total_hdr += len(hdr_files)
    total_img += len(img_files)

    for hdr in hdr_files:
        img = hdr[:-4] + ".img"
        matched = img in img_files

        if matched:
            complete_pairs += 1

        records.append({
            "Folder": os.path.basename(os.path.dirname(root)),
            "HDR File": hdr,
            "IMG File": img if matched else "",
            "Complete Pair": matched
        })

report = os.path.join(base, "OASIS_NIfTI_pair_report.csv")
pd.DataFrame(records).to_csv(report, index=False)

print("\nTOTAL MRI FOLDERS:", len(set(r["Folder"] for r in records)))
print("TOTAL HDR FILES:", total_hdr)
print("TOTAL IMG FILES:", total_img)
print("TOTAL COMPLETE PAIRS:", complete_pairs)

print("\nReport saved successfully!")
