CLIENTS = 8
PROVIDERS = 10
SENIORS = 3
NEEDS_SENIOR = [6, 7]

def is_qualified(client, provider):
    if client not in NEEDS_SENIOR:
        return True
    return provider < SENIORS

print(is_qualified(0, 9))
print(is_qualified(6, 9))
print(is_qualified(6, 2))
print(is_qualified(6, 3)) 