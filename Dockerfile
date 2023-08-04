FROM python:3.10

# Install system dependencies for OpenCV
RUN apt-get update && apt-get install -y libgl1-mesa-glx

# Set the working directory inside the container
WORKDIR /medico

# Copy the requirements file to the container and install dependencies
COPY ./requirements.txt /medico/requirements.txt
RUN pip install --no-cache-dir --upgrade -r /medico/requirements.txt

# Copy all the files from the current directory to the container
COPY . .

# Run the application using uvicorn
CMD ["uvicorn", "main:app", "--host", "127.0.0.1", "--port", "8000"]
