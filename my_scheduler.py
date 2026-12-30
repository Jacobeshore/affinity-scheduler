# A small simulation of a therapy clinic (all data is made up).
# Question: what changes when we schedule clients with providers they know?

import random

CLIENTS = 8
PROVIDERS = 10
SENIORS = 3
NEEDS_SENIOR = [6, 7]
CHANCE_OUT = 0.2
WEEKS = 12
SENIORS_FIRST = True 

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
    free = list(working)            # a copy, so the original doesn't change
    order = []
    if SENIORS_FIRST:
        order = list(NEEDS_SENIOR)  
    schedule = {}                   # client -> provider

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
        chosen = picker(client, options, history) 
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

# Adds up one 12-week run: total sessions, and how many pairs ever met
def score(history):
    sessions = 0
    pairs = 0
    for count in history.values():
        sessions += count
        if count > 0:
            pairs += 1
    return sessions, pairs


# Averages 1,000 runs, so one lucky run can't fool us
def compare(name, picker):
    total_sessions = 0
    total_pairs = 0
    for trial in range(1000):
        sessions, pairs = score(run(picker))
        total_sessions += sessions
        total_pairs += pairs
    filled = 100 * total_sessions / (1000 * CLIENTS * WEEKS)
    faces = total_pairs / (1000 * CLIENTS)
    print(name, "| sessions filled:", round(filled, 1), "% | providers per client:", round(faces, 1))


compare("Random  ", pick_random)
compare("Familiar", pick_familiar)