# A small simulation of a therapy clinic (all data is made up).
# Question: what changes when we schedule clients with providers they know?

import random

CLIENTS = 8
PROVIDERS = 10
SENIORS = 3
NEEDS_SENIOR = [6, 7]
CHANCE_OUT = 0.2
WEEKS = 12

# Hard rule: affinity can never override this
def is_qualified(client, provider):
    if client not in NEEDS_SENIOR:
        return True
    return provider < SENIORS   

# Each provider has a 20% chance of being out this week
def who_is_working():
    working = []
    for provider in range(PROVIDERS):
        if random.random() > CHANCE_OUT:
            working.append(provider)
    return working

# Ignores history
def pick_random(client, options, history):
    return random.choice(options)

# Picks whoever this client has seen most
def pick_familiar(client, options, history):
    random.shuffle(options)
    best = options[0]
    for provider in options:
        if history[(client, provider)] > history[(client, best)]:
            best = provider
    return best

# Gives each client one provider for the week, if possible
def schedule_week(working, history, picker):   
    free = list(working)        # a copy, so the original doesn't change
    order = list(NEEDS_SENIOR)  # client -> provider
    schedule = {}

    # Clients with the fewest options choose first
    for client in range(CLIENTS):
        if client not in order:
            order.append(client)

    
    for client in order:
        options = []
        for provider in free:
            if is_qualified(client, provider):
                options.append(provider)
        if not options:
            continue                              # nobody can see them this week
        chosen = picker(client, options, history) # was: random.choice(options)
        schedule[client] = chosen
        free.remove(chosen)                       # no double-booking
    return schedule

# Runs 12 weeks. Swap the picker to compare two clinics
def run(picker):
    history = {}                            # (client, provider) -> past sessions
    for client in range(CLIENTS):
        for provider in range(PROVIDERS):
            history[(client, provider)] = 0 # nobody has met yet

    for week in range(WEEKS):
        schedule = schedule_week(who_is_working(), history, picker)
        for client, provider in schedule.items():
            history[(client, provider)] += 1 # they met this week
    return history

# Each row is a client, each number is sessions with providers 0 to 9
history = run(pick_familiar)                          # test: pick_random or pick_familiar
for client in range(CLIENTS):
    counts = []
    for provider in range(PROVIDERS):
        counts.append(history[(client, provider)])
    print("Client", client, counts)



     
        


