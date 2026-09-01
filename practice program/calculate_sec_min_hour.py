
total_seconds = 3672

hours=total_seconds//3600# 1 hour= 3600 seconds
remaining=total_seconds%3600

minutes=remaining//60# 1 minute= 60 seconds
remaining=remaining%60

seconds=remaining

print(f"total seconds are {total_seconds}")
print(f"calculated time is  {hours}:{minutes}:{seconds}")

# output-----
# total seconds are 3672
# calculated time is  1:1:12