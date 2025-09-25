FROM python:3.13-slim

# ติดตั้ง dependencies ของระบบที่ OpenCV ต้องใช้
RUN apt-get update && apt-get install -y \
    libgl1 \
    libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

# ตั้ง working directory
WORKDIR /app

# คัดลอกไฟล์ requirements.txt
COPY requirements.txt .

# ติดตั้ง Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# คัดลอกไฟล์โปรเจกต์เข้า container
COPY . .

# รัน Python script
CMD ["python", "test.py"]
