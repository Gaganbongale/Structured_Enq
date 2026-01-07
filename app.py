import sys

def assign_category(avg_cost):
    if avg_cost >= 5000:
        return "Luxury"
    elif 3500 <= avg_cost <= 4999:
        return "Premium"
    elif 2000 <= avg_cost <= 3499:
        return "Standard"
    else:
        return "Economy"


def main():
    # Expecting 6 values: days1 cost1 days2 cost2 days3 cost3
    days1 = int(sys.argv[1])
    cost1 = int(sys.argv[2])

    days2 = int(sys.argv[3])
    cost2 = int(sys.argv[4])

    days3 = int(sys.argv[5])
    cost3 = int(sys.argv[6])

    total_cost = (days1 * cost1) + (days2 * cost2) + (days3 * cost3)
    average_cost = total_cost / 3

    category = assign_category(average_cost)

    print("Average Rental Cost:", average_cost)
    print("Category:", category)


if __name__ == "__main__":
    main()
