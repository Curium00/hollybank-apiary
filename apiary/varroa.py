"""Issue #8: varroa mite check from an alcohol-wash sample."""


def mite_percentage(mites, bees):
    """Mites per 100 bees, to one decimal place."""
    return round(mites / bees * 100, 1)


def needs_treatment(mites, bees, threshold=3.0):
    """Treat the colony when more than 3 mites per 100 bees were found."""
    return mite_percentage(mites, bees) > threshold 
