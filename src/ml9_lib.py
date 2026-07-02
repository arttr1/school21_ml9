import hashlib
from glob import glob
import os

def clear_duplicates(images_path):
    images_list = glob(images_path)

    duplicates = {}
    images_to_delete = []

    for image in images_list:
        with open(image, "rb") as img:
            hash = hashlib.md5(img.read()).hexdigest()

            duplicates.setdefault(hash, [])
            duplicates[hash].append(image)

    for hash, hash_duplicates in duplicates.items():
        if len(hash_duplicates) > 1:

            images_to_delete.extend(hash_duplicates[1:])
            for x in hash_duplicates[1:]:
                os.remove(x)

    for i in range(len(images_to_delete)):
        images_to_delete[i] = os.path.splitext(os.path.basename(images_to_delete[i]))[0]
    return images_to_delete
