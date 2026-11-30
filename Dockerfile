FROM python:3.10.11
WORKDIR /app
COPY requirements.txt /app/
RUN pip install --timeout=1000  --retries 5  --no-cache-dir -r requirements.txt
COPY . /app
EXPOSE 8502
CMD [ "streamlit","run","app.py" ]
