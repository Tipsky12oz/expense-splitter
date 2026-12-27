import os

mode = os.getenv("APP_MODE", "development")
print(mode)

import logging
logging.basicConfig(level=logging.INFO)

logging.warning("Задача не найдена")
logging.info("Приложение запущено")
logging.error("Не удалось сохранить задачи")