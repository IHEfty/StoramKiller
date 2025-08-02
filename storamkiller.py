import os
import time
import threading

def consume_ram():
    memory_hog = []
    try:
        while True:
            memory_hog.append([0] * 10_000_000)  # ~40MB per allocation
            print(f"[RAM] Allocated {len(memory_hog)*40} MB")
            time.sleep(1)
    except MemoryError:
        print("[RAM] Memory limit reached!")

def consume_storage(path, file_size_mb=100):
    file_count = 0
    data = b'0' * (file_size_mb * 1024 * 1024)  # 100 MB of zeros
    try:
        while True:
            filename = os.path.join(path, f"tempfile_{file_count}.bin")
            with open(filename, "wb") as f:
                f.write(data)
            print(f"[Storage] Created {filename}")
            file_count += 1
            time.sleep(1)
    except OSError as e:
        print(f"[Storage] Disk full or error: {e}")

if __name__ == "__main__":
    storage_path = "/tmp"  # Change as needed

    ram_thread = threading.Thread(target=consume_ram, daemon=True)
    storage_thread = threading.Thread(target=consume_storage, args=(storage_path,), daemon=True)

    ram_thread.start()
    storage_thread.start()

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("Stopping resource consumption.")
