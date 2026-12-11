FROM python:3.12-slim

# Set the working directory inside the image.
WORKDIR /app

# Install Python dependencies first to improve build-cache reuse.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the application code, templates and static files.
COPY app.py .
COPY templates/ ./templates/
COPY static/ ./static/

# Document the port used by Flask.
EXPOSE 5000

# Start the Flask application.
CMD ["python", "app.py"]
