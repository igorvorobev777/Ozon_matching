import os
import gdown

FILES_TO_DOWNLOAD = {
    "models/ce_e5/model.safetensors": "https://drive.google.com/file/d/17oYBCq0SbDivfkpSZR5xcfT94bIypkkw/view?usp=sharing",
    "models/ce_fold0/model.safetensors": "https://drive.google.com/file/d/1VwYWMyJT1edL31AEvpuE1lbZH78o8vOe/view?usp=sharing",
    "models/ce_she5/model.safetensors": "https://drive.google.com/file/d/1INyMHt_MmSmxuFnYfJ2-_lZksmJSQWkh/view?usp=sharing",
    "models/ce_sh/model.safetensors": "https://drive.google.com/file/d/1-DGO-mSGWA2M6hBNW21ijaE7zohYfrR7/view?usp=sharing",
}

def main():
    print("Проверка наличия моделей...")
    
    for local_path, drive_url in FILES_TO_DOWNLOAD.items():
        if os.path.exists(local_path):
            print(f"Уже существует: {local_path}")
            continue
            
        print(f"Скачивание: {local_path}")
        
        # Создаем директорию, если её нет
        os.makedirs(os.path.dirname(local_path), exist_ok=True)
        
        gdown.download(drive_url, local_path, quiet=False)
        print(f"Успешно сохранено: {local_path}")

if __name__ == "__main__":
    main()