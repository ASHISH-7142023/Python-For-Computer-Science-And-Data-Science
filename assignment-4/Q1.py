import random

def create_random_list(N):
    random_list = [random.randint(1, 100) for _ in range(N)]
    list_sum = sum(random_list)
    average = list_sum / N
    return random_list, list_sum, average
N =5
random_list, list_sum, average = create_random_list(N)
print(f"List: {random_list}")
print(f"Sum: {list_sum}")
print(f"Average: {average}")