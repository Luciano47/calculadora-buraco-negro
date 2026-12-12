"""
Calculadora de buracos negros — o que é fisicamente calculável.
Todos os valores em unidades do SI internamente.
"""
import math

# --- Constantes físicas ---
G       = 6.67430e-11       # m³ kg⁻¹ s⁻²
c       = 2.99792458e8      # m/s
M_sun   = 1.98892e30        # kg
ly      = 9.4607e15         # m (ano-luz)
h_bar   = 1.054571817e-34   # J·s
k_B     = 1.380649e-23      # J/K
ano     = 3600 * 24 * 365.25

class BuracoNegro:
    def __init__(self, nome, massa_solar, distancia_ly):
        self.nome = nome
        self.M    = massa_solar * M_sun
        self.dist_m  = distancia_ly * ly
        self.dist_ly = distancia_ly

    # ---------- Tamanho ----------
    @property
    def r_s(self):
        """Raio de Schwarzschild (horizonte de eventos)."""
        return 2 * G * self.M / c**2

    @property
    def diametro_horizonte(self):
        return 2 * self.r_s

    @property
    def esfera_fotons(self):
        """Onde a luz orbita em círculo (1.5 r_s)."""
        return 1.5 * self.r_s

    @property
    def isco(self):
        """Órbita circular estável mais interna (3 r_s)."""
        return 3 * self.r_s

    # ---------- Termodinâmica ----------
    def temperatura_hawking(self):
        """Temperatura de Hawking (K)."""
        return h_bar * c**3 / (8 * math.pi * G * self.M * k_B)

    def tempo_evaporacao_anos(self):
        """Tempo até evaporação por radiação Hawking (anos)."""
        t_s = 5120 * math.pi * G**2 * self.M**3 / (h_bar * c**4)
        return t_s / ano

    # ---------- Relatividade perto do horizonte ----------
    def dilatacao_temporal(self, r):
        """Fator dτ/dt para observador estacionário a raio r (r > r_s)."""
        if r <= self.r_s:
            return 0.0
        return math.sqrt(1 - self.r_s / r)

    def forca_maré(self, altura=1.8):
        """Aceleração de maré (m/s²) sentida por um corpo de 'altura' metros
        radialmente orientado no horizonte."""
        return (2 * G * self.M / self.r_s**3) * altura

    def tempo_queda_horizonte(self):
        """Tempo próprio (s) de queda livre do infinito até o horizonte."""
        return (2/3) * self.r_s / c

    def relatorio(self):
        r_s_km = self.r_s / 1000
        print(f"\n=== {self.nome} ===")
        print(f"Distância da Terra:      {self.dist_ly:,.0f} anos-luz "
              f"({self.dist_m:.2e} m)")
        print(f"Massa:                   {self.M/M_sun:.3g} massas solares")
        print(f"Raio de Schwarzschild:   {r_s_km:,.3f} km")
        print(f"Diâmetro do horizonte:   {2*r_s_km:,.3f} km")
        print(f"Esfera de fótons:        {1.5*r_s_km:,.3f} km")
        print(f"ISCO (última órbita):    {3*r_s_km:,.3f} km")
        print(f"Temperatura Hawking:     {self.temperatura_hawking():.3e} K")
        print(f"Tempo de evaporação:     {self.tempo_evaporacao_anos():.3e} anos")
        print(f"Força de maré (1,8 m):   {self.forca_maré():.3e} m/s² "
              f"({self.forca_maré()/9.81:.3e} g)")
        print(f"Queda até o horizonte:   {self.tempo_queda_horizonte():.3e} s "
              f"(tempo próprio do viajante)")


# --- Catálogo de buracos negros conhecidos ---
catalogo = [
    BuracoNegro("Gaia BH1 (mais próximo)",    9.62,    1560),
    BuracoNegro("Cygnus X-1",                21.2,     7200),
    BuracoNegro("Sagittarius A* (Via Láctea)", 4.3e6, 26000),
    BuracoNegro("M87* (primeira foto)",       6.5e9,   5.3e7),
    BuracoNegro("TON 618 (ultramassivo)",     6.6e10,  1.04e10),
]

for bn in catalogo:
    bn.relatorio()

# --- Exemplo: dilatação temporal caindo em Sgr A* ---
print("\n=== Dilatação temporal ao se aproximar de Sgr A* ===")
sgr = catalogo[2]
for fracao in [2.0, 1.5, 1.1, 1.01, 1.001]:
    r = fracao * sgr.r_s
    print(f"  r = {fracao:5.3f}·r_s  →  dτ/dt = {sgr.dilatacao_temporal(r):.6f}")