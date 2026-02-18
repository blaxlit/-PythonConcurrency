import threading
import time

def background_task():
    for i in range(5):
        print(f"[Thread] กำลังทำงานเบื้องหลัง... {i+1}")
        time.sleep(1)

print("--- ทดสอบ Threading ---")
t = threading.Thread(target=background_task)
t.start()

print("[Main] โปรแกรมหลักทำงานต่อได้เลย ไม่ต้องรอ Thread จบ")
t.join()