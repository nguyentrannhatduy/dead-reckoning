import matplotlib.pyplot as plt
from technique.integrate import integrate_to_pos

pos = integrate_to_pos()

plt.figure(figsize=(8,8))
plt.plot(pos[:,0], pos[:,1])

plt.xlabel("X")
plt.ylabel("Y")
plt.axis("equal")
plt.grid(True)

plt.savefig("mapTracking.png")
