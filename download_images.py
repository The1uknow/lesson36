# бинг хуйня нихуя фоток нет пришлось заебаться парсить с гугла через айкровлер ибо ебал я с гугл апи сейчас заебываться
# извинити за мат :/

from bing_image_downloader import downloader
import os
import shutil

brands = {
    "BMW": "BMW",
    "Porsche": "Porsche",
    "Koenigsegg": "Koenigsegg"
}

output_base = 'car_brand_classifier/data'

for brand, query in brands.items():
    print(f"\n🔍 Скачиваю: {brand}")
    downloader.download(
        query,
        limit=500,
        output_dir=output_base,
        adult_filter_off=True,
        force_replace=True,
        timeout=60
    )

    downloaded_path = os.path.join(output_base, query)
    target_path = os.path.join(output_base, brand)

    os.makedirs(target_path, exist_ok=True)

    for fname in os.listdir(downloaded_path):
        src = os.path.join(downloaded_path, fname)
        dst = os.path.join(target_path, fname)
        shutil.move(src, dst)

    shutil.rmtree(downloaded_path)

    final_count = len(os.listdir(target_path))
    print(f"✅ {brand}: скачано {final_count} изображений")