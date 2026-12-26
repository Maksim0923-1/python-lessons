length = 1400
days = 2
meters_per_day = 3

meters_per_worker = days * meters_per_day
workers = length // meters_per_worker
if length % meters_per_worker != 0:
    workers += 1

print(workers)
