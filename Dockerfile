# 
FROM python:3.10

# 
WORKDIR /medico

# 
COPY ./requirements.txt /medico/requirements.txt

# 
RUN pip install --no-cache-dir --upgrade -r /medico/requirements.txt

# 
COPY . .

# 
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "80"]
