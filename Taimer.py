def povtoro4ka(timer):
    def dikirator(func):
        def wrapper():
            total = 0
            for i in range(100):
                total += i
                print("Молния Максим")
                print(f"{total} мс")
            return total
        return wrapper
    return dikirator

@povtoro4ka(0)
def pisanina():
    print("dodept")
pisanina()