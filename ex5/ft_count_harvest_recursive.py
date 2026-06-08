def ft_count_harvest_recursive():
    days = int(input("Days until harvest: "))

    def rec(i):
        if i > days:
            return
        print("Day", i)
        rec(i + 1)
    rec(1)
    print("Harvest time!")
