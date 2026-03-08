import os
import shutil
import random

source = "dataset_augmented"
destination = "split_dataset"

splits = ["train","val","test"]
ratios = [0.7, 0.15, 0.15]

for split in splits:
    for class_name in os.listdir(source):
        os.makedirs(os.path.join(destination, split, class_name), exist_ok=True)

for class_name in os.listdir(source):
    files = os.listdir(os.path.join(source, class_name))
    random.shuffle(files)

    total = len(files)
    train_end = int(ratios[0]*total)
    val_end = int((ratios[0]+ratios[1])*total)

    for i, file in enumerate(files):
        src = os.path.join(source, class_name, file)

        if i < train_end:
            dst = os.path.join(destination,"train",class_name,file)
        elif i < val_end:
            dst = os.path.join(destination,"val",class_name,file)
        else:
            dst = os.path.join(destination,"test",class_name,file)

        shutil.copy(src,dst)

print("✅ Dataset Split Complete")