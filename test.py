import time
def timer():
    seconds = 0
    for result in range(31):
        time.sleep(1)
        seconds += 1
        return 30 - result
    return True
        
print(timer())