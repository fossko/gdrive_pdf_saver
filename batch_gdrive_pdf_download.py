import os
import sys
import time
import logging
from typing import List

from gdrive_pdf_saver import GoogleDrivePdfSaver


logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


def read_links(csv_path: str) -> List[str]:
    links: List[str] = []
    if not os.path.exists(csv_path):
        raise FileNotFoundError(f"Файл не найден: {csv_path}")
    with open(csv_path, 'r', encoding='utf-8') as f:
        for raw in f:
            url = raw.strip()
            if not url or url.startswith('#'):
                continue
            links.append(url)
    return links


def download_all(csv_path: str, headless: bool = False, wait_after_each: float = 6.0) -> None:
    links = read_links(csv_path)
    if not links:
        logger.warning("Список ссылок пуст")
        return

    logger.info(f"Найдено ссылок: {len(links)}")

    saver = GoogleDrivePdfSaver(headless=headless)

    # Запускаем один драйвер на всю сессию
    if not saver.start_driver():
        logger.error("Не удалось запустить драйвер")
        return

    success_count = 0
    fail_count = 0

    try:
        for idx, url in enumerate(links, start=1):
            logger.info(f"[{idx}/{len(links)}] Обработка: {url}")
            try:
                # 1) Получаем название файла (и переходим на страницу)
                filename = saver.get_file_title(url)
                if not filename:
                    raise RuntimeError("Не удалось получить название файла")

                # 2) Прокрутка до конца (ожидание подгрузки)
                if not saver.scroll_to_bottom():
                    raise RuntimeError("Не удалось прокрутить документ")

                # 3) Доп. ожидание и выполнение JS скачивания
                time.sleep(3)
                if not saver.execute_pdf_download_script(filename):
                    raise RuntimeError("Не удалось выполнить JS для скачивания")

                # 4) Ждем завершения скачивания браузером
                time.sleep(wait_after_each)

                success_count += 1
                logger.info(f"Успех: '{filename}.pdf'")
            except Exception as e:
                fail_count += 1
                logger.error(f"Сбой при обработке ссылки: {e}")
                # Переход к следующей ссылке
                continue
    finally:
        saver.close()
        logger.info("Драйвер закрыт")

    logger.info(f"Готово. Успехов: {success_count}, Ошибок: {fail_count}")


if __name__ == "__main__":
    # Использование: python batch_gdrive_pdf_download.py [gpdf.csv] [--headless]
    csv_path = "gpdf.csv"
    headless = False

    for arg in sys.argv[1:]:
        if arg.lower() == "--headless":
            headless = True
        else:
            csv_path = arg

    download_all(csv_path, headless=headless)

