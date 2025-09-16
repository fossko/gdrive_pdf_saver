#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Примеры использования GoogleDrivePdfSaver для сохранения PDF файлов с Google Drive
"""

from gdrive_pdf_saver import GoogleDrivePdfSaver
import time

def example_single_file():
    """Пример сохранения одного PDF файла"""
    print("=== Пример сохранения одного PDF файла ===")
    
    # URL файла на Google Drive (замените на свой)
    gdrive_url = "https://drive.google.com/file/d/YOUR_FILE_ID/view"
    
    # Создаем экземпляр класса
    saver = GoogleDrivePdfSaver(headless=False)
    
    try:
        # Сохраняем PDF
        success = saver.save_pdf_from_gdrive(gdrive_url)
        
        if success:
            print("✅ PDF файл успешно сохранен!")
        else:
            print("❌ Ошибка при сохранении PDF файла!")
            
    except Exception as e:
        print(f"❌ Ошибка: {e}")
    finally:
        saver.close()

def example_multiple_files():
    """Пример сохранения нескольких PDF файлов"""
    print("\n=== Пример сохранения нескольких PDF файлов ===")
    
    # Список URL файлов на Google Drive
    gdrive_urls = [
        "https://drive.google.com/file/d/FILE_ID_1/view",
        "https://drive.google.com/file/d/FILE_ID_2/view",
        "https://drive.google.com/file/d/FILE_ID_3/view"
    ]
    
    # Создаем экземпляр класса
    saver = GoogleDrivePdfSaver(headless=True)  # headless=True для массовой обработки
    
    try:
        for i, url in enumerate(gdrive_urls, 1):
            print(f"\n--- Обрабатываю файл {i}/{len(gdrive_urls)} ---")
            print(f"URL: {url}")
            
            # Сохраняем PDF
            success = saver.save_pdf_from_gdrive(url)
            
            if success:
                print(f"✅ Файл {i} успешно сохранен!")
            else:
                print(f"❌ Ошибка при сохранении файла {i}")
            
            # Пауза между файлами
            if i < len(gdrive_urls):
                print("Жду 5 секунд перед следующим файлом...")
                time.sleep(5)
                
    except Exception as e:
        print(f"❌ Ошибка: {e}")
    finally:
        saver.close()

def example_with_custom_settings():
    """Пример с пользовательскими настройками"""
    print("\n=== Пример с пользовательскими настройками ===")
    
    gdrive_url = "https://drive.google.com/file/d/YOUR_FILE_ID/view"
    
    # Создаем экземпляр с пользовательскими настройками
    saver = GoogleDrivePdfSaver(headless=False)
    
    try:
        # Запускаем драйвер
        if not saver.start_driver():
            print("❌ Не удалось запустить драйвер")
            return
        
        # Получаем название файла
        filename = saver.get_file_title(gdrive_url)
        if not filename:
            print("❌ Не удалось получить название файла")
            return
        
        print(f"📄 Название файла: {filename}")
        
        # Прокручиваем страницу
        if not saver.scroll_to_bottom():
            print("❌ Не удалось прокрутить страницу")
            return
        
        print("📜 Страница прокручена до конца")
        
        # Ждем загрузки
        print("⏳ Жду загрузки...")
        time.sleep(5)
        
        # Выполняем JavaScript код
        if not saver.execute_pdf_download_script(filename):
            print("❌ Не удалось выполнить JavaScript код")
            return
        
        print("🔧 JavaScript код выполнен")
        
        # Ждем скачивания
        print("⏳ Жду завершения скачивания...")
        time.sleep(10)
        
        print(f"✅ PDF файл '{filename}.pdf' успешно сохранен!")
        
    except Exception as e:
        print(f"❌ Ошибка: {e}")
    finally:
        saver.close()

def main():
    """Основная функция с меню выбора"""
    print("🚀 Google Drive PDF Saver - Примеры использования")
    print("=" * 50)
    
    while True:
        print("\nВыберите пример:")
        print("1. Сохранение одного PDF файла")
        print("2. Сохранение нескольких PDF файлов")
        print("3. Пример с пользовательскими настройками")
        print("4. Выход")
        
        choice = input("\nВведите номер (1-4): ").strip()
        
        if choice == "1":
            example_single_file()
        elif choice == "2":
            example_multiple_files()
        elif choice == "3":
            example_with_custom_settings()
        elif choice == "4":
            print("👋 До свидания!")
            break
        else:
            print("❌ Неверный выбор. Попробуйте снова.")

if __name__ == "__main__":
    main()

