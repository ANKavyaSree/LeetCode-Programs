import math

def bulb_switch(n):
    return math.isqrt(n)


if __name__ == "__main__":
    n = int(input("Enter the number of bulbs: "))
    result = bulb_switch(n)
    print("Number of bulbs that are ON:", result)
