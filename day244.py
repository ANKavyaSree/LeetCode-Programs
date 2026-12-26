# Day 244 - LeetCode 3842: Toggle Light Bulbs

def toggleLightBulbs(bulbs):
    on = set()

    for bulb in bulbs:
        if bulb in on:
            on.remove(bulb)  # Switch OFF
        else:
            on.add(bulb)     # Switch ON

    return sorted(on)


# User input
bulbs = list(map(int, input("Enter bulb numbers separated by spaces: ").split()))

result = toggleLightBulbs(bulbs)

print("Bulbs that are ON:", result)
