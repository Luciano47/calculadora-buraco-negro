import math

# Physical constants
G = 6.67430e-11  # m^3 kg^-1 s^-2
c = 299792458.0  # m/s
M_sun = 1.98892e30  # kg
ly = 9.4607e15  # m
h_bar = 1.054571817e-34
k_B = 1.380649e-23

def schwarzschild_radius(mass_kg):
    return 2 * G * mass_kg / c**2

def photon_sphere(mass_kg):
    return 1.5 * schwarzschild_radius(mass_kg)

def isco(mass_kg):
    return 3 * schwarzschild_radius(mass_kg)

def hawking_temperature(mass_kg):
    return h_bar * c**3 / (8 * math.pi * G * mass_kg * k_B)

def evaporation_time(mass_kg):
    return 5120 * math.pi * G**2 * mass_kg**3 / (h_bar * c**4)

# Known black holes
black_holes = {
    "Sagittarius A*": {"mass": 4.3e6, "distance_ly": 26000},
    "Cygnus X-1": {"mass": 21.2, "distance_ly": 7200},
    "M87*": {"mass": 6.5e9, "distance_ly": 53e6},
    "Gaia BH1": {"mass": 9.62, "distance_ly": 1560},
    "TON 618": {"mass": 6.6e10, "distance_ly": 1.04e10},
    "V616 Mon (A0620-00)": {"mass": 6.6, "distance_ly": 3400},
    "GW150914 (remnant)": {"mass": 62, "distance_ly": 1.3e9},
}
if __name__ == "__main__":
    for nome, dados in black_holes.items():
        m = dados["mass"] * M_sun
        print(f"🕳️  {nome}: {dados['mass']:g} massas solares, "
              f"raio {schwarzschild_radius(m)/1000:,.1f} km, "
              f"esfera de fotons {photon_sphere(m)/1000:,.1f} km, "
              f"ISCO {isco(m)/1000:,.1f} km, "
              f"Hawking {hawking_temperature(m):.3e} K")
