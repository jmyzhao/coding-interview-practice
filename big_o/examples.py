

def ex01_sum_product(array):
    sum = 0
    product = 1

    for i in range (0, len(array)):
        sum += array[i]

    for i in range (0, len(array)): # this is repeated from above
        product *= array[i] # this can be combined with sum loop

    print(f'Sum: {sum}, Product: {product}')

def main():
    ex01_sum_product([1, 2, 3, 4, 5])

if __name__ == '__main__':
    main()