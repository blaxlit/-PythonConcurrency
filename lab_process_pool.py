from concurrent.futures import ProcessPoolExecutor
import os

def cpu_bound_task(n):
    print(f"Process ID {os.getpid()} กำลังคำนวณ...")
    return sum(i * i for i in range(n))

if __name__ == "__main__":
    numbers = [5_000_000, 5_000_000, 5_000_000, 5_000_000]
    print("--- ทดสอบ Process Pool (CPU Bound) ---")
    
    with ProcessPoolExecutor() as executor:
        results = list(executor.map(cpu_bound_task, numbers))
    
    print(f"ผลลัพธ์การคำนวณ: {len(results)} รายการสำเร็จ")