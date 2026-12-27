"""
    Logging module for data tools.
"""
from pathlib import Path
from dataclasses import dataclass
import pandas as pd
from PIL import Image

BASE_DIR = "./data/base"  
csv_path = Path(BASE_DIR) / "image_metadata.csv"


@dataclass
class ImageData:
    """
    Data class to hold image metadata.
    """
    description: str
    filename: str
    compress: str
    size: tuple[int, int]
    
def main():
    image_data_list = []
    images = Path(BASE_DIR).glob("*.tiff")
    for image in images:
        compression = get_compression(image)   
        file_name = image.stem
        description = file_name.split('_')[-1]
        img_data = ImageData(description=description, filename=file_name, compress=compression)
        image_data_list.append(img_data)

    df = pd.DataFrame([data.__dict__ for data in image_data_list])
    df.to_csv(csv_path, index=False)
    print(f"Image metadata saved to {csv_path}")
    

def get_compression(image_path: Path) -> str:
    """
    Get the compression type of a TIFF image.
    """
    try: 
        with Image.open(image_path) as img:
            compression = img.info.get('compression', 'No compression info')
            print(f"Image: {image_path.name}, Compression: {compression}")
            return compression
    except Exception as e:
        print(f"Error processing {image_path.name}: {e}")
        return "Error"
    