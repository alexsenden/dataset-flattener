import argparse

from dataset_flattener import flatten_dataset


def parse_args():
    parser = argparse.ArgumentParser(
        description="Caption images from a dataset using a VLM."
    )
    parser.add_argument(
        "--image_dir",
        type=str,
        required=True,
        help="The path of the directory for images in the dataset.",
    )
    parser.add_argument(
        "--caption_dir",
        type=str,
        required=True,
        help="The path of the directory for captions in the dataset.",
    )
    parser.add_argument(
        "--output_dir",
        type=str,
        required=True,
        help="The directory to save the flattened dataset to.",
    )
    return parser.parse_args()


def main():
    args = parse_args()
    flatten_dataset(
        args.image_dir,
        args.caption_dir,
        args.output_dir,
    )


main()
