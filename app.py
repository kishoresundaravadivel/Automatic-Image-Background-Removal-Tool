from pathlib import Path
from rembg import remove
from PIL import Image

def remove_background(input_path, output_path):
    input_file = Path(input_path)
    output_file = Path(output_path)

    if not input_file.is_file():
        raise FileNotFoundError(f"Input image not found: {input_file}")

    with Image.open(input_file) as image:
        result = remove(image)
        result.save(output_file, format="PNG")

    print(f"Background removed successfully: {output_file}")

if __name__ == "__main__":
    input_path = input("Enter the input image path: ").strip()
    output_path = input("Enter the output PNG path (for example, result.png): ").strip()

    if not output_path:
        output_path = "result.png"
    elif Path(output_path).suffix.lower() != ".png":
        output_path = str(Path(output_path).with_suffix(".png"))

    try:
        remove_background(input_path, output_path)
    except Exception as error:
        print(f"Could not process the image: {error}")
