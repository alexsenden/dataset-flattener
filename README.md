# Dataset Flattener

Flexible dataset preprocessing tool to flatten datasets consisting of captioned images into one directory.

This tool is designed for easy integration with my [VLM-Captioner](https://github.com/alexsenden/vlm-captioning), and for easy downstream training using [SimpleTuner](https://github.com/bghira/SimpleTuner).

**Ex.**

_Input File Structure:_

```
dataset/
├── image_folder/
|   ├── subdir1/
|   │   ├── image_1.png
|   │   ├── image_2.png
|   │   └── ...
|   └── subdir2/
|       ├── image_1001.png
|       └── ...
└── caption_folder/
    ├── subdir1/
    │   ├── image_1.txt
    │   ├── image_2.txt
    │   └── ...
    └── subdir2/
        ├── image_1001.txt
        └── ...
```

_Output File Structure:_

```
dataset/
└── data/
    ├── subdir1__image_1.png
    ├── subdir1__image_1.txt
    ├── subdir1__image_2.png
    ├── subdir1__image_2.txt
    ├── subdir2__image_1001.png
    ├── subdir2__image_1001.txt

```

### Usage:

This project has no external dependencies.

To flatten a dataset, simply run the following command:

```
python dataset_flattener_cli.py --image_dir=<image_dir> --caption_dir=<caption_dir> --output_dir=<output_dir>
```
