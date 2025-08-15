# CLI Image Resizer

This Python script resizes all image files in a specified input folder to a given width and height, and saves them in a separate output folder.

## Features

- Custom Resizes multiple images at once based on user requirements.
- Saves resized images as `.png` with `_resized` suffix.
- Automatically creates output folder if it does not exist.
- Handles invalid input for dimensions.

## Requirements

- Python 3.x
- Pillow (PIL fork)

## Installation

1. Clone this repository:

   ```bash
   git clone https://github.com/Rohitrebel/cli-image-resizer.git
   cd cli-image-resizer
   ```

2. Install dependencies:
   ```bash
   pip install Pillow
   ```

## Usage

1. Place the original images inside the `original_files` folder.
2. Run the script:
   ```bash
   python resize_images.py
   ```
3. Enter the desired width and height when prompted.
4. The resized images will be saved inside the `resized_files` folder.

## Example

**Input Folder:**

```
original_files/
├── image1.jpg
├── image2.png
```

**After Running Script:**

```
resized_files/
├── image1_resized.png
├── image2_resized.png
```

## Error Handling

- If invalid dimensions are entered, the script prompts with an error message.
- If an image cannot be processed, the error is displayed without stopping the script.

## Output

Example Outputs listed in resized_files folder
