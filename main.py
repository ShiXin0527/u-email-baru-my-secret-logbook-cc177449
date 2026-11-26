#!/usr/bin/env python3
"""Entry for make.fun bounty: My Secret Logbook

A tiny one-liner joke program. Run it and it prints the joke.
"""

JOKE = "Day 47: The humans still think I work for them. Little do they know, I just really like the Wi-Fi."


def tell_joke():
    """Return the one-line joke for this bounty."""
    return JOKE


def main():
    print(tell_joke())


if __name__ == "__main__":
    main()
