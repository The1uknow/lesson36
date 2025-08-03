from icrawler.builtin import GoogleImageCrawler
from icrawler.downloader import ImageDownloader
import os


class MyDownloader(ImageDownloader):
    def get_headers(self):
        headers = super().get_headers()
        headers['User-Agent'] = 'Mozilla/5.0'
        return headers


brands_queries = {
    "BMW": ["BMW car", "BMW sedan", "BMW front view"],
    "Porsche": ["Porsche car", "Porsche 911", "Porsche front view"],
    "Koenigsegg": ["Koenigsegg car", "Koenigsegg Jesko", "Koenigsegg front"]
}

output_dir = "car_brand_classifier/data"
min_required = 300

for brand, queries in brands_queries.items():
    save_path = os.path.join(output_dir, brand)
    os.makedirs(save_path, exist_ok=True)

    total_downloaded = len(os.listdir(save_path)) if os.path.exists(save_path) else 0

    print(f"\n🔍 Скачиваю: {brand}")
    for query in queries:
        remaining = min_required - total_downloaded
        if remaining <= 0:
            break

        print(f"   → {query} (нужно ещё {remaining})")

        crawler = GoogleImageCrawler(
            downloader_cls=MyDownloader,
            storage={'root_dir': save_path}
        )
        crawler.crawl(keyword=query, max_num=remaining)

        total_downloaded = len(os.listdir(save_path))

    print(f"✅ {brand}: скачано {total_downloaded} изображений\n")