Python 3.12.6 (tags/v3.12.6:a4a2d2b, Sep  6 2024, 20:11:23) [MSC v.1940 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
import random
import copy

def value_generator(v_range, quantity):
    generated_values = []
    for _ in range(quantity):
        while True:
            num = random.randint(0, v_range)
            if num not in generated_values:
                generated_values.append(num)
                break
    generated_values.sort()
    return generated_values

generated_values = value_generator(500, 10)
print("Starting values =", generated_values)


