import os
from PIL import Image

input_folder = './original_files'
output_folder = './resized_files'

try:
    resize_width = int(input("Enter the width you want to resize the image files: "))
    resize_height = int(input("Enter the height you want to resize the image files: "))
except ValueError:
    print("Error: Enter a number")
    exit()

os.makedirs(output_folder, exist_ok=True)

images_list = os.listdir(input_folder)

for image_file in images_list:
    try:
        # Create the full path
        image_path = os.path.join(input_folder, image_file)
        
        # Open only if it's an image
        with Image.open(image_path) as loaded_image:
            resized_image = loaded_image.resize((resize_width, resize_height))
            
            filename, _ = os.path.splitext(image_file)
            output_image_path = os.path.join(output_folder, f"{filename}_resized.png")
            
            resized_image.save(output_image_path, 'PNG')
            print(f"Processed: {image_file}")
    
    except Exception as err:
        print(f"Error processing {image_file}: {err}")
