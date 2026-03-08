from PIL import Image
import os

dataset_path  = "dataset"
OUTPUT_PATH   = "dataset_clean"   # saves cleaned images here
IMG_SIZE      = (224, 224)        # MobileNetV2 expects 224x224
VALID_EXTENSIONS = ('.jpg', '.jpeg', '.png', '.bmp', '.webp')

print("=" * 50)
print("STEP 2 — RESIZING & STANDARDIZING")
print("=" * 50)

for class_folder in os.listdir(dataset_path):
    class_path  = os.path.join(dataset_path, class_folder)
    output_class = os.path.join(OUTPUT_PATH, class_folder)

    if not os.path.isdir(class_path):
        continue

    os.makedirs(output_class, exist_ok=True)
    print(f"\n📁 Processing: {class_folder.upper()}")

    count = 0
    for file in os.listdir(class_path):
        if not file.lower().endswith(VALID_EXTENSIONS):
            continue

        filepath    = os.path.join(class_path, file)
        output_file = os.path.join(output_class, f"{class_folder}_{count+1}.jpg")

        try:
            img = Image.open(filepath).convert('RGB')  # convert PNG/RGBA to RGB
            img = img.resize(IMG_SIZE)
            img.save(output_file, "JPEG", quality=95)
            count += 1
        except Exception as e:
            print(f"  ⚠ Skipped {file}: {e}")

    print(f"  ✅ Saved {count} images to {output_class}")

print("\n✅ All images preprocessed into 'dataset_clean' folder!")
print("Use 'dataset_clean' in train.py instead of 'dataset'")
