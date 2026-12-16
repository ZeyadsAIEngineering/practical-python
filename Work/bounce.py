# bounce.py
#
# Exercise 1.5
Initial_height = 100  # Initial height of the ball in meters
Bounce_factor = 0.6  # The ball bounces back to 60% of
bounce_count = 0

while bounce_count != 11:
    print(bounce_count, end=" ")
    print(round(Initial_height, 4))
    Initial_height = Initial_height * Bounce_factor
    bounce_count = bounce_count + 1 


