"""
Chance of fertile egg.py
by Nathan Pelletier
started April 4 2026

Stupid idea. I created an item in my game and wanted to test it. 5% chance each day to spawn 1 chicken
from an egg. Someone then asked, could a group of 6 survive on that. Assuming 100 days of survival
How many chickens could they spawn? 

Follow up question, how many chickens could those chickens spawn?
Google brought up 5 eggs per week on a laying chicken.
But it takes them 18 weeks to become fertile. 
Or 126 days. Ok so the follow up question is a mute point. 

But thats boring. So what if they became fertile after a week?
"""

from random import randint


def is_fertile():
    roll = randint(1,100)
    if roll > 94:
        return True
    else:
        return False
    
def hundred_days():
    count = 0
    eggs = 0
    #introducing week count to get chickens settled for 1 week before laying begins
    week_count = 0
    for i in range(100):
        if is_fertile() == True:
            week_count = week_count + 1
        if i % 7 == 0:
            eggs = eggs + (count * 5)
            count = count + week_count
            week_count = 0
            print("At the end of week " + str(int(i/7)) + " there were " + str(count) + " chickens and " + str(eggs) + " eggs.")
    print()
    print("At the end of 100 days there were: " + str(count + week_count) + " chickens")
    print("And there were: " + str(eggs) + " eggs")

hundred_days()

