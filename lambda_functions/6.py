def find_farthest_orbit(list_of_orbits):
    planets = [(a, b) for a, b in list_of_orbits if a != b]
    return max(planets, key=lambda orbit: orbit[0] * orbit[1])
