"""
Calculadora de buracos negros
Tudo o que é fisicamente possível calcular de fora.
"""
import math

# Constantes
G = 6.67430e-11
c = 2.99792458e8
M_sun = 1.98892e30
ly = 9.4607e15
h_bar = 1.054571817e-34
k_B = 1.380649e-23

class BuracoNegro:
    def __init__(self, nome, massa_solar, distancia_anos_luz):
        self.nome = nome
        self.M = massa_solar * M_sun
        self.distancia_m = distancia_anos_luz * ly
        self.distancia_ly = distancia_anos_luz
    
    @property
    def raio_schwarzschild(self):
        return 2 * G * self.M / c**2
    
    @property
    def diametro_horizonte(self):
        return 2 * self.raio_schwarzschild
    
    @property
    def esfera_fotons(self):
        return 1.5 * self.raio_schwarzschild
    
    @property
    def isco(self):
        return 3 * self.raio_schwarzschild
    
    def temperatura_hawking(self):
        return h_bar * c**3 / (8 * math.pi * G * self.M * k_B)
    
    def tempo_evaporacao(self):
        anos = 5120 * math.pi * G**2 * self.M**3 / (h_bar * c**4) / (3600*24*365.25)
        return anos
    
    def forca_maré(self, altura_pessoa=1.8):
        r = self.raio_schwarzschild
        accel_por_metro = 2 * G * self.M / r**3
        return accel_por_metro * altura_pessoa  # m/s²
    
    def dilatacao_temporal(self, r):
        if r <= self.raio_schwarzschild:
            return 0
        return math.sqrt(1 - self.raio_schwarzschild/r)
    
    def tempo_queda_horizonte(self):
        # Tempo próprio de queda livre do repouso no infinito até horizonte
        return math.pi * G * self.M / c**3
if __name__ == "__main__":
    for nome, massa, dist in [("Gaia BH1", 9.62, 1560), ("Cygnus X-1", 21.2, 7200),
                              ("Sagittarius A*", 4.3e6, 26000), ("M87*", 6.5e9, 53e6)]:
        bn = BuracoNegro(nome, massa, dist)
        print(f"🕳️  {nome}: raio {bn.raio_schwarzschild/1000:,.1f} km, "
              f"Hawking {bn.temperatura_hawking():.3e} K, "
              f"evaporacao {bn.tempo_evaporacao():.3e} anos")
