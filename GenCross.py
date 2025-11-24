import random

def crossover(parent1, parent2):
    # Choose a random crossover point
    point = random.randint(1, len(parent1) - 1)

    # Create two children
    child1 = parent1[:point] + parent2[point:]
    child2 = parent2[:point] + parent1[point:]

    return child1, child2

p1 = [2, 4, 7, 8, 5]
p2 = [9, 1, 3, 6, 4]

child1, child2 = crossover(p1, p2)
print("Child 1:", child1)
print("Child 2:", child2)
