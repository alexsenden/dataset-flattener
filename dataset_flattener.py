import os
import shutil


def flatten_dataset_recursive(image_dir, caption_dir, output_dir, file_prefix=""):
    for item in os.listdir(image_dir):
        item_path = os.path.join(image_dir, item)
        if os.path.isdir(item_path):
            caption_path = os.path.join(caption_dir, item)
            if not os.path.isdir(caption_path):
                print(
                    f"WARNING: Image directory {item_path} does not contain a corresponding caption directory {caption_path}. Skipping."
                )
                continue

            new_prefix = item if file_prefix == "" else f"{file_prefix}__{item}"
            flatten_dataset_recursive(item_path, caption_path, output_dir, new_prefix)
        else:
            caption_path = os.path.join(caption_dir, f"{os.path.splitext(item)[0]}.txt")
            if not os.path.isfile(caption_path):
                print(
                    f"WARNING: Image file {item_path} does not contain a corresponding caption file {caption_path}. Skipping."
                )
                continue

            new_image_filename = item if file_prefix == "" else f"{file_prefix}__{item}"
            new_caption_filename = f"{os.path.splitext(new_image_filename)[0]}.txt"

            shutil.copy2(item_path, os.path.join(output_dir, new_image_filename))
            shutil.copy2(caption_path, os.path.join(output_dir, new_caption_filename))


def flatten_dataset(image_dir, caption_dir, output_dir):
    if not os.path.isdir(image_dir):
        raise ValueError(
            f"Image directory {image_dir} does not exist or is not a directory."
        )
    if not os.path.isdir(caption_dir):
        raise ValueError(
            f"Caption directory {caption_dir} does not exist or is not a directory."
        )
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    flatten_dataset_recursive(image_dir, caption_dir, output_dir)
