import requests
from pathlib import Path
import zipfile
from bs4 import BeautifulSoup
import pandas as pd
import re
import shutil


DATASET_PATH = "https://sipi.usc.edu/database/misc.zip"
PAGE_PATH = "https://sipi.usc.edu/database/database.php?volume=misc"
RAW_SAVE_DIR = "data/raw"
UNZIP_DIR = "data/base"
ZIP_PATH = Path(RAW_SAVE_DIR) / "sipi_misc.zip"
SIPI_CSV_PATH = Path(RAW_SAVE_DIR) / "SIPI_file_name.csv"

def _download_dataset() -> None:
    try:
        response = requests.get(DATASET_PATH)
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        print(f"Failed to download dataset: {e}")
        exit(1)
    with open(ZIP_PATH, "wb") as f:
        f.write(response.content)
    print(f"Dataset downloaded to {RAW_SAVE_DIR}")

def _unzip_dataset() -> None:
    file = zipfile.ZipFile(ZIP_PATH)
    file.extractall(UNZIP_DIR)
    print(f"Dataset unzipped to {UNZIP_DIR}")

def _download_page_data() -> None:
    try:
        page_data = requests.get(PAGE_PATH)
        page_data.raise_for_status()
    except requests.exceptions.RequestException as e:
        print(f"Failed to download page data: {e}")
        exit(1)
    page_text = BeautifulSoup(page_data.text, "html.parser")
    with open(SIPI_CSV_PATH, "w") as f:
        table_data = page_text.find_all("pre")[0].text
        table_data = "\n".join([re.sub(r"\s\s+", ",", row) for row in table_data.split("\n")])
        f.write(table_data)
    print(f"Page data saved to {SIPI_CSV_PATH}")

def _clean_files() -> None:
    filepathlist = pd.read_csv(SIPI_CSV_PATH)
    filepathlist.columns = filepathlist.columns.str.strip()
    filepathlist['Description'] = [disc.strip().replace(" ","_") for disc in filepathlist['Description']]

    for _, row in filepathlist.iterrows():
        original_path = Path(f"{UNZIP_DIR}/misc/{row['Filename'].strip()}.tiff")
        new_name = f"{row['Description']}_{row['Filename'].strip()}_{row['Type'].strip()}.tiff"
        new_path = Path(UNZIP_DIR) / "misc" / new_name
        if original_path.exists():
            original_path.rename(new_path)
    print("Filenames cleaned and updated.")
    

if __name__ == "__main__":
    Path(RAW_SAVE_DIR).mkdir(parents=True, exist_ok=True)
    Path(UNZIP_DIR).mkdir(parents=True, exist_ok=True)

    if not ZIP_PATH.exists():
        _download_dataset()
    
    if not any(Path(UNZIP_DIR).iterdir()):
        _unzip_dataset()
    
    if not SIPI_CSV_PATH.exists():
        _download_page_data()
    
    files = Path(UNZIP_DIR).glob('**/*')
    [shutil.move(file, Path(UNZIP_DIR)/file.name) for file in files if file.is_file()]
    shutil.rmtree(Path(UNZIP_DIR)/'misc', ignore_errors=True)
    
    _clean_files()
    
