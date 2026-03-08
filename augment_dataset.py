import os
import numpy as np
from tensorflow.keras.preprocessing.image import ImageDataGenerator, img_to_array, load_img, save_img

# ==============================
# SETTINGS
# ==============================

INPUT_DIR = "dataset_clean"       # Your cleaned dataset
OUTPUT_DIR = "dataset_augmented"  # New bigger dataset
IMG_SIZE = (224, 224)
AUG_PER_IMAGE = 5   # Number of augmented images per original image

# ==============================
# AUGMENTATION SETTINGS
# ==============================

datagen = ImageDataGenerator(
    rotation_range=30,
    zoom_range=0.2,
    width_shift_range=0.2,
    height_shift_range=0.2,
    shear_range=0.2,
    horizontal_flip=True,
    brightness_range=[0.7, 1.3],
    fill_mode='nearest'
)

print("=" * 60)
print("STARTING DATA AUGMENTATION & SAVING")
print("=" * 60)

# ==============================
# PROCESS EACH CLASS FOLDER
# ==============================

for class_name in os.listdir(INPUT_DIR):

    input_class_path = os.path.join(INPUT_DIR, class_name)
    output_class_path = os.path.join(OUTPUT_DIR, class_name)

    if not os.path.isdir(input_class_path):
        continue

    os.makedirs(output_class_path, exist_ok=True)

    print(f"\n📁 Processing class: {class_name.upper()}")

    image_count = 0

    for img_file in os.listdir(input_class_path):

        img_path = os.path.join(input_class_path, img_file)

        try:
            img = load_img(img_path, target_size=IMG_SIZE)
            img_array = img_to_array(img)
            img_array = np.expand_dims(img_array, axis=0)

            # Save original image also
            original_save_path = os.path.join(output_class_path, f"original_{image_count}.jpg")
            save_img(original_save_path, img_array[0])

            # Generate augmented images
            aug_iter = datagen.flow(img_array, batch_size=1)

            for i in range(AUG_PER_IMAGE):
                aug_img = next(aug_iter)[0]
                aug_save_path = os.path.join(
                    output_class_path,
                    f"{class_name}_aug_{image_count}_{i}.jpg"
                )
                save_img(aug_save_path, aug_img)

            image_count += 1

        except Exception as e:
            print(f"⚠ Skipped {img_file}: {e}")

    print(f"✅ Completed {class_name}")

print("\n🎉 All augmented images saved in 'dataset_augmented' folder!")
