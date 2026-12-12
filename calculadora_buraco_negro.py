#!/usr/bin/env python3
"""Calculadora de Buraco Negro - Luciano47

Calcula as propriedades de um buraco negro a partir da massa:
raio de Schwarzschild, temperatura de Hawking, entropia,
tempo de evaporacao, gravidade na superficie e luminosidade.

Uso:
    python3 calculadora_buraco_negro.py              # exemplos famosos
    python3 calculadora_buraco_negro.py 10           # 10 massas solares
    python3 calculadora_buraco_negro.py --teste      # prova
"""
import math, sys

G = 6.67430e-11        # constante gravitacional (m3/kg/s2)
C = 299_792_458.0      # velocidade da luz (m/s)
HBAR = 1.054571817e-34 # constante de Planck reduzida (J*s)
KB = 1.380649e-23      # constante de Boltzmann (J/K)
M_SOL = 1.98847e30     # massa do Sol (kg)
ANO = 365.25 * 24 * 3600

def propriedades(massa_kg):
    if massa_kg <= 0:
        raise ValueError('massa deve ser positiva')
    rs = 2 * G * massa_kg / C**2                              # raio de Schwarzschild (m)
    temp = HBAR * C**3 / (8 * math.pi * G * massa_kg * KB)    # Hawking (K)
    area = 4 * math.pi * rs**2
    entropia = KB * C**3 * area / (4 * G * HBAR)              # Bekenstein-Hawking (J/K)
    evaporacao_anos = 5120 * math.pi * G**2 * massa_kg**3 / (HBAR * C**4) / ANO
    gravidade = C**4 / (4 * G * massa_kg)                     # na superficie (m/s2)
    return {'raio_km': rs / 1000, 'temperatura_k': temp,
            'entropia_jk': entropia, 'evaporacao_anos': evaporacao_anos,
            'gravidade_ms2': gravidade}

def mostrar(nome, massas_solares):
    p = propriedades(massas_solares * M_SOL)
    print(f"🕳️  {nome} ({massas_solares:g} massas solares)")
    print(f"   Raio de Schwarzschild : {p['raio_km']:,.2f} km")
    print(f"   Temperatura Hawking   : {p['temperatura_k']:.3e} K")
    print(f"   Entropia              : {p['entropia_jk']:.3e} J/K")
    print(f"   Evaporacao completa   : {p['evaporacao_anos']:.3e} anos")
    print(f"   Gravidade superficie  : {p['gravidade_ms2']:.3e} m/s2\n")

def teste():
    sol = propriedades(M_SOL)
    terra = propriedades(5.972e24)
    checks = [
        ('raio do Sol ~2,95 km', abs(sol['raio_km'] - 2.953) < 0.01),
        ('raio da Terra ~8,87 mm', abs(terra['raio_km'] * 1e6 - 8.87) < 0.05),
        ('temp Hawking solar ~6,17e-8 K', abs(sol['temperatura_k'] / 6.17e-8 - 1) < 0.02),
        ('evaporacao solar ~2e67 anos', 1e67 < sol['evaporacao_anos'] < 1e68),
        ('mais massa = mais frio', propriedades(10 * M_SOL)['temperatura_k'] < sol['temperatura_k']),
        ('massa invalida recusada', _recusa()),
    ]
    for nome, ok in checks:
        print(('ok - ' if ok else 'FALHOU - ') + nome)
    aprovadas = sum(ok for _, ok in checks)
    print(f'OK - {aprovadas}/{len(checks)} verificacoes aprovadas')
    return 0 if aprovadas == len(checks) else 1

def _recusa():
    try:
        propriedades(-1); return False
    except ValueError:
        return True

if __name__ == '__main__':
    if '--teste' in sys.argv:
        sys.exit(teste())
    if len(sys.argv) > 1:
        mostrar('Seu buraco negro', float(sys.argv[1].replace(',', '.')))
    else:
        mostrar('Buraco negro de massa solar', 1)
        mostrar('Cygnus X-1', 21)
        mostrar('Sagittarius A* (centro da Via Lactea)', 4.3e6)
        mostrar('M87* (primeira foto)', 6.5e9)
