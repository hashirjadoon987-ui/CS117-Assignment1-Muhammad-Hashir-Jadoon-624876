# Calculate unloaded and loaded divider voltages.
def loaded_divider(vs, r1, r2, rl):
    parallel = (r2 * rl) / (r2 + rl)
    unloaded = vs * r2 / (r1 + r2)
    loaded = vs * parallel / (r1 + parallel)
    return unloaded, loaded


print(loaded_divider(12, 1000, 1000, 500))
print(loaded_divider(12, 100, 100, 100))
