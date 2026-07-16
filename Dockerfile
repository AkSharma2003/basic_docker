# use Python 3.11 base image
FROM python:3.13-slim

# set working directory
WORKDIR /app


# copy requarements and install dependencies
COPY requirements.txt  .
RUN pip install --no-cache-dir -r requirements.txt

# Copy rest of application code
COPY . .


# Expose the application port
EXPOSE 8000

# comand to start FastAPI Application
CMD [ "uvicorn", "app:app", "--host","0.0.0.0", "--port", "8000" ]




# for run :-docker build -t paimatho/app name .

