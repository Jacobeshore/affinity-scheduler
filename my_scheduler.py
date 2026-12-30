import random

CLIENTS = 8
PROVIDERS = 10
SENIORS = 3
NEEDS_SENIOR = [6, 7]
CHANCE_OUT = 0.2

def is_qualified(client, provider):
    if client not in NEEDS_SENIOR:
        return True
    return provider < SENIORS   

def who_is_working():
    working = []
    for provider in range(PROVIDERS):
        if random.random() > CHANCE_OUT:
            working.append(provider)
    return working

def schedule_week(working):
    free = list(working)
    schedule = {}
    for client  in range(CLIENTS):
        options = []
        for provider in free:
            if is_qualified(client, provider):
                options.append(provider)
        if not options:
            continue
        chosen = random.choice(options)
        schedule[client] = chosen
        free.remove(chosen)
    return schedule

working = who_is_working()
print("Working:", working)
print("Schedule:", schedule_week(working))

     
        


