FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY homework_30.py test_homework_30.py ./
CMD ["pytest", "-v", "--alluredir=allure-results"]