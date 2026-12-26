def score(ring, sector=None):
    if sector is None:
        return scoring[ring]
    return scoring[ring][sector]
