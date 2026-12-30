# Affinity Scheduler

A small Python simulation of a therapy clinic. It asks: **what changes when clients are scheduled with providers they already know?**

All the data is made up. It isn't based on any real clinic or company's software.

## How it works

Each week for 12 weeks, 8 clients need one session each, and there are 10 providers.

- Each provider has a 20% chance of being out in any week.
- Two clients can only see one of the three senior providers. This rule is never broken.
- **Affinity** is the number of past sessions a client and provider have had together.

I compared two ways of choosing a provider:

- **Random:** anyone who is free and qualified.
- **Familiar:** whoever the client has seen the most.

## What I found

Averages over thousands of simulated 12-week runs:

| Who chooses first | Picker | Sessions filled | Different providers per client |
|---|---|---|---|
| Clients in number order | Random | 82% | 5.8 |
| Clients in number order | Familiar | 82% | 2.0 |
| Clients who need a senior | Random | 94% | 5.5 |
| Clients who need a senior | Familiar | 94% | 2.4 |

1. **Affinity made care more consistent.** Clients saw about 2 different people instead of about 6, with no real change in sessions filled.
2. **Affinity didn't fix access.** Clients who needed a senior often got nobody, because clients who could see anyone had already taken the seniors.
3. **Changing the order did.** Letting the clients with the fewest options choose first filled more sessions than affinity did.
4. **Someone still waits.** When too many providers are out, the last client in line misses their session.

To see the first two rows, set `SENIORS_FIRST = False` at the top of `my_scheduler.py`. The last two use `True`.

## Run it

You need Python 3 and nothing else.

```
python3 my_scheduler.py
```

## Limits

- It counts sessions and familiar faces. It says nothing about health outcomes.
- The results depend on the numbers I chose, such as how many seniors there are.
- It leaves out times of day, travel, cancellations and client preferences.

## Next

- Share missed sessions more fairly, so the same client isn't always last.
- Plan the whole week at once and compare it with going one client at a time.

## How I built it

I built this while learning Python, with Claude as a tutor. Claude planned the steps, gave me partly finished functions to complete, and helped me debug and write this README. Letting the clients with the fewest options go first was my answer to a problem I saw in the results.
