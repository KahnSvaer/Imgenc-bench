from PIL import Image
from pathlib import Path
import cv2

PROCESS_DIR = "data/processed"
BASE_DIR = "data/base"


    
def convert_tif_to_png(
    input_file:Path, 
    output_folder:Path = Path(PROCESS_DIR)
) -> None:
    pass


def process_files(
    input_folder:Path = Path(BASE_DIR),
    output_folder:Path = Path(PROCESS_DIR)
) -> None:
    output_folder.mkdir(parents=True, exist_ok=True)

    content = input_folder.glob("*.tiff")
    files = [file for file in content if file.is_file()]
    for file in files:
        convert_tif_to_png(file, output_folder)
        print(f"Processed {file.name} to {output_folder}")


if __name__ == "__main__":
    process_files()




    