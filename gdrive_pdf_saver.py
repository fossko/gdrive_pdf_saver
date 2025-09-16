import os
import time
import re
from seleniumbase import Driver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from selenium.webdriver.common.keys import Keys
import logging

# Настройка логирования
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class GoogleDrivePdfSaver:
    def __init__(self, headless=False):
        """
        Инициализация GoogleDrivePdfSaver
        
        Args:
            headless (bool): Запуск браузера в фоновом режиме
        """
        self.driver = None
        self.headless = headless
        
    def start_driver(self):
        """Запуск драйвера SeleniumBase"""
        try:
            options = {
                "headless": self.headless,
                "uc": True,  # Использование undetected-chromedriver
                "disable_gpu": True,
                "no_sandbox": True,
                "disable_dev_shm_usage": True
            }
            
            self.driver = Driver(uc=True, headless=self.headless)
            logger.info("Драйвер успешно запущен")
            return True
        except Exception as e:
            logger.error(f"Ошибка при запуске драйвера: {e}")
            return False
    
    def get_file_title(self, url):
        """
        Получение названия файла из заголовка страницы
        
        Args:
            url (str): URL файла на Google Drive
            
        Returns:
            str: Название файла или None в случае ошибки
        """
        try:
            if not self.driver:
                logger.error("Драйвер не запущен")
                return None
                
            logger.info(f"Открываю URL: {url}")
            self.driver.get(url)
            
            # Ждем загрузки страницы
            time.sleep(3)
            
            # Получаем заголовок страницы
            title = self.driver.title
            logger.info(f"Заголовок страницы: {title}")
            
            # Извлекаем название файла из заголовка
            # Обычно формат: "filename.pdf - Google Drive"
            if " - Google Drive" in title:
                filename = title.replace(" - Google Drive", "").strip()
            else:
                # Если формат другой, берем весь заголовок
                filename = title.strip()
            
            # Убираем расширение .pdf если есть
            if filename.endswith('.pdf'):
                filename = filename[:-4]
                
            logger.info(f"Извлеченное название файла: {filename}")
            return filename
            
        except Exception as e:
            logger.error(f"Ошибка при получении названия файла: {e}")
            return None
    
    # def scroll_to_bottom(self):
    #     """Прокрутка страницы до конца для загрузки всего содержимого"""
    #     try:
    #         logger.info("Начинаю прокрутку страницы")
    #         # Ждем загрузки
    #         time.sleep(2)
                
    #         # Получаем высоту страницы
    #         last_height = self.driver.execute_script("return document.body.scrollHeight")
            
    #         while True:
    #             # Ждем загрузки
    #             time.sleep(2)
                
    #             # Прокручиваем вниз
    #             self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
                
    #             # Ждем загрузки
    #             time.sleep(2)
                
    #             # Получаем новую высоту
    #             new_height = self.driver.execute_script("return document.body.scrollHeight")
                
    #             # Если высота не изменилась, значит достигли конца
    #             if new_height == last_height:
    #                 break
                    
    #             last_height = new_height
                
    #         # Прокручиваем обратно вверх
    #         self.driver.execute_script("window.scrollTo(0, 0);")
    #         time.sleep(1)
            
    #         logger.info("Прокрутка завершена")
    #         return True
            
    #     except Exception as e:
    #         logger.error(f"Ошибка при прокрутке страницы: {e}")
    #         return False

    # def scroll_to_bottom(self):
    #     """Прокрутка страницы до конца через клавишу END"""
    #     try:
    #         # Ждем подгрузку
    #         time.sleep(2)
    #         logger.info("Начинаю прокрутку страницы через клавишу END")
            
    #         last_height = self.driver.execute_script("return document.body.scrollHeight")
            
    #         while True:
    #             # Нажимаем END
    #             self.driver.find_element("tag name", "body").send_keys(Keys.END)
                
    #             # Ждем подгрузку
    #             time.sleep(2)
                
    #             # Проверяем высоту
    #             new_height = self.driver.execute_script("return document.body.scrollHeight")
                
    #             if new_height == last_height:
    #                 break
                    
    #             last_height = new_height
            
    #         # Прокручиваем вверх (HOME)
    #         self.driver.find_element("tag name", "body").send_keys(Keys.HOME)
    #         time.sleep(1)

    #         logger.info("Прокрутка завершена")
    #         return True

    #     except Exception as e:
    #         logger.error(f"Ошибка при прокрутке страницы: {e}")
    #         return False
    

    # def scroll_to_bottom(self, pause: float = 1.5, page_down_batch: int = 6, max_rounds: int = 80) -> bool:
    #     """
    #     Прокрутка Google Drive PDF Viewer до конца: PAGE_DOWN по role=document,
    #     измерение высоты по прокручиваемому контейнеру.
    #     """
    #     try:
    #         logger.info("Прокрутка Drive Viewer через PAGE_DOWN")

    #         # 1) Находим контейнер (он реально скроллится)
    #         container_selector = "div.ndfHFb-c4YZDc-cYSp0e-s2gQvd.ndfHFb-c4YZDc-s2gQvd"
    #         container = self.driver.find_element("css selector", container_selector)

    #         # 2) Находим приёмник клавиш — сам документ
    #         target_selector = 'div[role="document"][tabindex="0"]'
    #         try:
    #             target = self.driver.find_element("css selector", target_selector)
    #         except NoSuchElementException:
    #             # запасной вариант — отправлять на контейнер
    #             logger.warning("role=document не найден, отправляю клавиши на контейнер")
    #             target = container

    #         # Фокус на цель
    #         try:
    #             target.click()
    #         except Exception:
    #             pass

    #         # Функции измерения высоты/позиции контейнера
    #         get_height = lambda: self.driver.execute_script("return arguments[0].scrollHeight;", container)
    #         get_view   = lambda: self.driver.execute_script("return [arguments[0].scrollTop + arguments[0].clientHeight, arguments[0].scrollHeight];", container)

    #         last_h = get_height()
    #         stagnant = 0

    #         for _ in range(max_rounds):
    #             # пачка PAGE_DOWN
    #             for _ in range(page_down_batch):
    #                 target.send_keys(Keys.PAGE_DOWN)
    #                 time.sleep(0.2)

    #             # небольшая подстраховка — прокрутить скроллтоп JS (иногда помогает)
    #             self.driver.execute_script("arguments[0].scrollTop += arguments[0].clientHeight * 0.9;", container)

    #             time.sleep(pause)

    #             new_h = get_height()
    #             view_pos, full_h = get_view()
    #             at_bottom = (full_h - view_pos) <= 5

    #             if new_h <= last_h and at_bottom:
    #                 logger.info("Достигнут конец документа")
    #                 break

    #             if new_h <= last_h:
    #                 stagnant += 1
    #             else:
    #                 stagnant = 0

    #             # если 2 итерации подряд стагнация — попробуем END
    #             if stagnant >= 2:
    #                 target.send_keys(Keys.END)
    #                 time.sleep(pause)
    #                 probe_h = get_height()
    #                 if probe_h > new_h:
    #                     new_h = probe_h
    #                     stagnant = 0

    #             last_h = new_h

    #         # Вернуться в начало (необязательно)
    #         try:
    #             target.send_keys(Keys.HOME)
    #         except Exception:
    #             pass

    #         return True

    #     except Exception as e:
    #         logger.error(f"Ошибка при прокрутке Drive Viewer: {e}")
    #         return False


    def scroll_to_bottom(self,
                                    pause: float = 1,         # пауза после пачки нажатий
                                    arrows_per_batch: int = 30, # сколько раз жать стрелку за один цикл
                                    key_delay: float = 0.01,    # задержка между нажатиями стрелки
                                    max_rounds: int = 1000) -> bool:
        """
        Прокрутка Google Drive PDF Viewer стрелкой вниз (ARROW_DOWN).
        Клавиши отправляем на role=document, высоту измеряем по скролл-контейнеру.
        """
        try:
            logger.info("Прокрутка Drive Viewer через ARROW_DOWN")

            # Прокручиваемый контейнер
            container_selector = "div.ndfHFb-c4YZDc-cYSp0e-s2gQvd.ndfHFb-c4YZDc-s2gQvd"
            container = self.driver.find_element("css selector", container_selector)

            # Приёмник клавиш — сам документ
            target_selector = 'div[role="document"][tabindex="0"]'
            try:
                target = self.driver.find_element("css selector", target_selector)
            except NoSuchElementException:
                logger.warning("role=document не найден, отправляю клавиши на контейнер")
                target = container

            # Дадим фокус
            try:
                target.click()
            except Exception:
                pass

            # Хелперы измерений
            get_height = lambda: self.driver.execute_script("return arguments[0].scrollHeight;", container)
            get_view   = lambda: self.driver.execute_script(
                "return [arguments[0].scrollTop + arguments[0].clientHeight, arguments[0].scrollHeight];",
                container
            )

            last_h = get_height()
            stagnant = 0

            for _ in range(max_rounds):
                # Пачка нажатий стрелки вниз
                for _ in range(arrows_per_batch):
                    try:
                        target.send_keys(Keys.ARROW_DOWN)
                    except Exception:
                        # Если вдруг не удалось послать событие — игнорируем разово
                        pass
                    time.sleep(key_delay)

                # Небольшая «подталкивающая» прокрутка контейнера (иногда помогает)
                try:
                    self.driver.execute_script("arguments[0].scrollTop += Math.floor(arguments[0].clientHeight*0.1);", container)
                except Exception:
                    pass

                time.sleep(pause)

                new_h = get_height()
                view_pos, full_h = get_view()
                at_bottom = (full_h - view_pos) <= 5

                if new_h <= last_h and at_bottom:
                    logger.info("Достигнут конец документа")
                    break

                if new_h <= last_h:
                    stagnant += 1
                else:
                    stagnant = 0

                # Fallback: если два цикла подряд роста нет — попробуем END
                # if stagnant >= 2:
                #     try:
                #         target.send_keys(Keys.END)
                #         time.sleep(pause)
                #         probe_h = get_height()
                #         if probe_h > new_h:
                #             new_h = probe_h
                #             stagnant = 0
                #     except Exception:
                #         pass

                last_h = new_h

            # Вернуть в начало (при желании)
            try:
                target.send_keys(Keys.HOME)
            except Exception:
                pass

            logger.info("Прокрутка завершена")
            return True

        except Exception as e:
            logger.error(f"Ошибка при прокрутке Drive Viewer (ARROW_DOWN): {e}")
            return False

    def execute_pdf_download_script(self, filename):
        """
        Выполнение JavaScript кода для скачивания PDF
        
        Args:
            filename (str): Название файла для сохранения
        """
        try:
            logger.info("Выполняю JavaScript код для скачивания PDF")
            
            # JavaScript код для скачивания PDF
            script = f"""
            let trustedURL;
            if (window.trustedTypes && trustedTypes.createPolicy) {{
                const policy = trustedTypes.createPolicy('myPolicy', {{
                    createScriptURL: (input) => {{
                        return input;
                    }}
                }});
                trustedURL = policy.createScriptURL('https://cdnjs.cloudflare.com/ajax/libs/jspdf/1.3.2/jspdf.min.js');
            }} else {{
                trustedURL = 'https://cdnjs.cloudflare.com/ajax/libs/jspdf/1.3.2/jspdf.min.js';
            }}

            // Load the jsPDF library using the trusted URL.
            let jspdf = document.createElement("script");
            jspdf.onload = function () {{
                // Generate a PDF from images with "blob:" sources.
                let pdf = new jsPDF();
                let elements = document.getElementsByTagName("img");
                for (let i = 0; i < elements.length; i++) {{
                    let img = elements[i];
                    if (!/^blob:/.test(img.src)) {{
                        continue;
                    }}
                    let canvasElement = document.createElement('canvas');
                    let con = canvasElement.getContext("2d");
                    canvasElement.width = img.width;
                    canvasElement.height = img.height;
                    con.drawImage(img, 0, 0, img.width, img.height);
                    let imgData = canvasElement.toDataURL("image/jpeg", 1.0);
                    pdf.addImage(imgData, 'JPEG', 0, 0);
                    if (i !== elements.length - 1) {{
                        pdf.addPage();
                    }}
                }}

                // Download the generated PDF with filename from page title.
                pdf.save("{filename}.pdf");
            }};
            jspdf.src = trustedURL;
            document.body.appendChild(jspdf);
            """
            
            # Выполняем JavaScript код
            self.driver.execute_script(script)
            
            logger.info(f"JavaScript код выполнен. PDF будет сохранен как {filename}.pdf")
            return True
            
        except Exception as e:
            logger.error(f"Ошибка при выполнении JavaScript кода: {e}")
            return False
    
    def save_pdf_from_gdrive(self, gdrive_url):
        """
        Основной метод для сохранения PDF с Google Drive
        
        Args:
            gdrive_url (str): URL файла на Google Drive
            
        Returns:
            bool: True если успешно, False в случае ошибки
        """
        try:
            # Запускаем драйвер
            if not self.start_driver():
                return False
            
            # Получаем название файла
            filename = self.get_file_title(gdrive_url)
            if not filename:
                logger.error("Не удалось получить название файла")
                return False
            
            # Прокручиваем страницу до конца
            if not self.scroll_to_bottom():
                logger.error("Не удалось прокрутить страницу")
                return False
            
            # Ждем дополнительное время для полной загрузки
            logger.info("Жду полной загрузки страницы...")
            time.sleep(5)
            
            # Выполняем JavaScript код для скачивания
            if not self.execute_pdf_download_script(filename):
                logger.error("Не удалось выполнить JavaScript код")
                return False
            
            # Ждем завершения скачивания
            logger.info("Жду завершения скачивания...")
            time.sleep(10)
            
            logger.info(f"PDF файл '{filename}.pdf' успешно сохранен!")
            return True
            
        except Exception as e:
            logger.error(f"Ошибка при сохранении PDF: {e}")
            return False
        
        finally:
            # Закрываем драйвер
            if self.driver:
                self.driver.quit()
                logger.info("Драйвер закрыт")
    
    def close(self):
        """Закрытие драйвера"""
        if self.driver:
            self.driver.quit()
            logger.info("Драйвер закрыт")


def main():
    """Основная функция для демонстрации работы"""
    # URL файла на Google Drive (замените на свой)
    gdrive_url = input("Введите URL файла на Google Drive: ").strip()
    
    if not gdrive_url:
        print("URL не может быть пустым!")
        return
    
    # Создаем экземпляр класса
    saver = GoogleDrivePdfSaver(headless=False)  # headless=False для отладки
    
    try:
        # Сохраняем PDF
        success = saver.save_pdf_from_gdrive(gdrive_url)
        
        if success:
            print("PDF файл успешно сохранен!")
        else:
            print("Ошибка при сохранении PDF файла!")
            
    except KeyboardInterrupt:
        print("\nОперация прервана пользователем")
    except Exception as e:
        print(f"Неожиданная ошибка: {e}")
    finally:
        saver.close()


if __name__ == "__main__":
    main()

