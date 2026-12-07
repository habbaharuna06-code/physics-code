print("Physics Formula Calculator - Set 3")
print("Choose a formula:")
print("a → p = m * v           (Momentum)")
print("b → ρ = m / V           (Density)")
print("c → P = W / t           (Power)")
print("d → V = I * R           (Ohm's Law)")
print("e → f = 1 / T           (Frequency)")

choice = input("Enter a, b, c, d, or e: ").lower()

# a → p = m * v
if choice == "a":
    print("\nFormula selected: p = m * v")
    m = float(input("Enter mass (m): "))
    v = float(input("Enter velocity (v): "))
    p = m * v
    print("Momentum =", p, "kg·m/s")

# b → ρ = m / V
elif choice == "b":
    print("\nFormula selected: ρ = m / V")
    m = float(input("Enter mass (m): "))
    V = float(input("Enter volume (V): "))
    rho = m / V
    print("Density =", rho, "kg/m³")

# c → P = W / t
elif choice == "c":
    print("\nFormula selected: P = W / t")
    W = float(input("Enter work done (W): "))
    t = float(input("Enter time (t): "))
    P = W / t
    print("Power =", P, "W")

# d → V = I * R
elif choice == "d":
    print("\nFormula selected: V = I * R")
    I = float(input("Enter current (I): "))
    R = float(input("Enter resistance (R): "))
    V = I * R
    print("Voltage =", V, "Volts")

# e → f = 1 / T
elif choice == "e":
    print("\nFormula selected: f = 1 / T")
    T = float(input("Enter period (T): "))
    f = 1 / T
    print("Frequency =", f, "Hz")

else:
    print("Invalid option. Please run the program again.")