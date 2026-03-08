from PIL import Image
import os

# -----------------------------
# SETTINGS
# -----------------------------
dataset_path = "dataset"
VALID_EXTENSIONS = ('.jpg', '.jpeg', '.png', '.bmp', '.webp')

total_removed = 0
total_ok = 0

print("=" * 50)
print("STEP 1 — CLEANING IMAGES")
print("=" * 50)

# -----------------------------
# CHECK IF DATASET EXISTS
# -----------------------------
if not os.path.exists(dataset_path):
    print("❌ ERROR: 'dataset' folder not found!")
    print("Current working directory:", os.getcwd())
    exit()


for class_folder in os.listdir(dataset_path):

    class_path = os.path.join(dataset_path, class_folder)

    if not os.path.isdir(class_path):
        continue

    print(f"\n📁 Class: {class_folder.upper()}")

    files = os.listdir(class_path)
    print(f"   Found {len(files)} files")

    for file in files:
        filepath = os.path.join(class_path, file)

        # Remove non-image files
        if not file.lower().endswith(VALID_EXTENSIONS):
            print(f"  ❌ Removed (wrong format): {file}")
            os.remove(filepath)
            total_removed += 1
            continue

        # Check corrupted images
        try:
            with Image.open(filepath) as img:
                img.verify()

            print(f"  ✅ OK: {file}")
            total_ok += 1

        except Exception as e:
            print(f"  ❌ Removed (corrupted): {file}")
            os.remove(filepath)
            total_removed += 1

# -----------------------------
# SUMMARY
# -----------------------------
print("\n" + "=" * 50)
print(f"✅ Good images : {total_ok}")
print(f"❌ Removed     : {total_removed}")
print("=" * 50)

print("\n✅ Cleaning done! Now run step2_preprocess.py")

