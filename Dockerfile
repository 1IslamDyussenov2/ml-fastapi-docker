# 1. Базовый образ Python
FROM python:3.10

# 2. Рабочая папка внутри контейнера
WORKDIR /app

# 3. Копируем все файлы проекта
COPY . .

# 4. Устанавливаем зависимости
RUN pip install --no-cache-dir fastapi uvicorn scikit-learn joblib numpy python-multipart

# 5. Запуск приложения
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]