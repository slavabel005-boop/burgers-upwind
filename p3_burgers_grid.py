import math

N = 40
L = 1
tau = 0.005
nu = 0.01
steps = 100

U = 1 # максимум начальной скорости 
print(f"Re = {U * L / nu}")

print(f"L = {L}, N = {N}, nu = {nu}, tau = {tau}, steps = {steps}, t = {steps * tau}")

h = L / N

v = []

for i in range(N + 1):
    x = i * h
    v.append(math.sin(math.pi * x))

v[0] = 0
v[N] = 0

v0 = v.copy()

xs = []

for i in range(N + 1):
    x = i * h
    xs.append(x)

for i in [5, 10, 20, 30, 38, 39]:

    tr = - tau / h * v[i] * (v[i] - v[i - 1])
    vi = tau * nu / h**2 * (v[i + 1] - 2 * v[i] + v[i - 1])

    print(f"i = {i}, x = {i * h:.3f}, перенос = {tr:.6f}, вязкость = {vi:.6f}, отношение = {abs(tr / vi):.1f}")
    

for n in range(steps):

    v_new = v.copy()

    for i in range(1, N):

         v_new[i] = v[i] - tau * v[i] * (v[i] - v[i-1]) / h + tau * nu * (v[i + 1] - 2 * v[i] + v[i - 1]) / h ** 2

    v = v_new

print(f"max v = {max(v):.4f}")

print(f"v[1] = {v[1]:.5f}")
print(f"v[20] = {v[20]:.5f}")
print(f"v[38] = {v[38]:.5f}")
print(f"v[39] = {v[39]:.5f}")
print(f"v[40] = {v[40]:.5f}")

for i in [5, 10, 20, 30, 36, 37, 38, 39]:

    tr = - tau / h * v[i] * (v[i] - v[i - 1])
    vi = tau * nu / h**2 * (v[i + 1] - 2 * v[i] + v[i - 1])
    
    print(f"i = {i}, x = {i * h:.3f}, перенос = {tr:.6f}, вязкость = {vi:.6f}, отношение = {abs(tr / vi):.1f}")
        



import matplotlib.pyplot as plt

plt.plot(xs, v0, '--', label='t = 0')   # начальный профиль
plt.plot(xs, v, label='t = 0.5')        # профиль после расчёта
plt.xlabel('x'); plt.ylabel('u')
plt.legend()
plt.savefig('burgers_t05.png', dpi=120)
plt.show()
