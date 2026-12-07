"""Simulated Payment Gateway, kept in its own module (NFR-10). The card number is never stored."""


def charge(card_number, amount):
    """The test card ending in 0002 is declined, every other number is approved."""
    return not card_number.replace(' ', '').endswith('0002')
