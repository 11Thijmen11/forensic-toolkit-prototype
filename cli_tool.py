import os
import hashlib
import time

def detect_device():
    return "USB Drive (16GB) detected"

def create_image():
    time.sleep(1)
    return "Image created: evidence.img"

def analyze_files():
    files = os.listdir(".")
    return files

def generate_hash():
    data = "forensic_data"
    hash_value = hashlib.sha256(data.encode()).hexdigest()
    return hash_value

def generate_report():
    with open("report.txt", "w") as f:
        f.write("Forensic Report\n")
    return "Report generated"