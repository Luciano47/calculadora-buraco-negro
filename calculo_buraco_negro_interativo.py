#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
============================================================
 CALCULADORA DE BURACOS NEGROS
 ------------------------------------------------------------
 Calcula tamanho, distância, dilatação temporal, forças de
 maré, temperatura de Hawking e tempo de evaporação.

 IMPORTANTE: o "interior" de um buraco negro NÃO é observável.
 Tudo além do horizonte de eventos é extrapolação teórica da
 Relatividade Geral. O programa deixa isso explícito.
============================================================
"""

import math
import sys

# ------------------------------------------------------------------
# Constantes físicas (SI)
# ------------------------------------------------------------------
G      = 6.67430e-11         # m³ kg⁻¹ s⁻²   (constante gravitacional)
C      = 2.99792458e8        # m/s           (velocidade da luz)
M_SUN  = 1.98892e30          # kg            (massa solar)
LY     = 9.4607e15           # m             (ano-luz)
H_BAR  = 1.054571817e-34     # J·s
K_B    = 1.380649e-23        # J/K
ANO    = 3600 * 24 * 365.25  # s
G_TERRA = 9.80665            # m/s²


# ------------------------------------------------------------------
# Classe principal
# ------------------------------------------------------------------
class BuracoNegro:
    """Representa um buraco negro de Schwarzschild (sem rotação)."""

    def __init__(self, nome, massa_solar, distancia_ly):
        self.nome        = nome
        self.massa_solar = massa_solar
        self.M           = massa_solar * M_SUN
        self.dist_ly     = distancia_ly
        self.dist_m      = distancia_ly * LY

    # ---------- Tamanho ----------
    @property
    def r_s(self):
        """Raio de Schwarzschild (horizonte de eventos), em metros."""
        return 2 * G * self.M / C**2

    @property
    def diametro(self):
        return 2 * self.r_s

    @property
    def esfera_fotons(self):
        """Raio onde a luz orbita em círculo (1.5 r_s)."""
        return 1.5 * self.r_s

    @property
    def isco(self):
        """Órbita circular estável mais interna (3 r_s)."""
        return 3 * self.r_s

    # ---------- Termodinâmica ----------
    def temperatura_hawking(self):
        """Temperatura de Hawking em Kelvin."""
        return H_BAR * C**3 / (8 * math.pi * G * self.M * K_B)

    def tempo_evaporacao_anos(self):
        """Tempo até evaporação total por radiação Hawking (anos)."""
        t_s = 5120 * math.pi * G**2 * self.M**3 / (H_BAR * C**4)
        return t_s / ANO

    # ---------- Relatividade ----------
    def dilatacao_temporal(self, r):
        """Fator dτ/dt para observador estacionário a raio r (r ≥ r_s)."""
        if r <= self.r_s:
            return 0.0
        return math.sqrt(1 - self.r_s / r)

    def forca_mare(self, altura=1.8):
        """Aceleração de maré (m/s²) no horizonte sobre corpo de 'altura' m."""
        return (2 * G * self.M / self.r_s**3) * altura

    def tempo_queda(self):
        """Tempo próprio (s) de queda livre do infinito até o horizonte."""
        return (2 / 3) * self.r_s / C

    # ---------- Utilidades ----------
    def _fmt_dist(self):
        if self.dist_ly >= 1e6:
            return f"{self.dist_ly:.3e} anos-luz ({self.dist_m:.2e} m)"
        return f"{self.dist_ly:,.0f} anos-luz ({self.dist_m:.2e} m)"

    def _fmt_tempo(self, segundos):
        if segundos < 60:
            return f"{segundos:.3g} s"
        if segundos < 3600:
            return f"{segundos/60:.3g} min"
        if segundos < 86400:
            return f"{segundos/3600:.3g} h"
        if segundos < ANO:
            return f"{segundos/86400:.3g} dias"
        if segundos < ANO * 1e3:
            return f"{segundos/ANO:.3g} anos"
        return f"{segundos/ANO:.3e} anos"

    def relatorio(self):
        linhas = []
        linhas.append("=" * 60)
        linhas.append(f"  {self.nome}")
        linhas.append("=" * 60)
        linhas.append(f"  Massa:                  {self.massa_solar:.4g} massas solares")
        linhas.append(f"  Distância da Terra:     {self._fmt_dist()}")
        linhas.append(f"  Raio de Schwarzschild:  {self.r_s/1000:,.3f} km")
        linhas.append(f"  Diâmetro do horizonte:  {self.diametro/1000:,.3f} km")
        linhas.append(f"  Esfera de fótons:       {self.esfera_fotons/1000:,.3f} km")
        linhas.append(f"  ISCO (última órbita):   {self.isco/1000:,.3f} km")
        linhas.append(f"  Temp. de Hawking:       {self.temperatura_hawking():.3e} K")
        linhas.append(f"  Tempo de evaporação:    {self._fmt_tempo(self.tempo_evaporacao_anos()*ANO)}")
        linhas.append(f"  Força de maré (1,8 m):  {self.forca_mare():.3e} m/s² "
                      f"({self.forca_mare()/G_TERRA:.3e} g)")
        linhas.append(f"  Queda até o horizonte:  {self._fmt_tempo(self.tempo_queda())} "
                      f"(tempo próprio)")
        linhas.append("-" * 60)
        linhas.append(self._diagnostico())
        linhas.append("=" * 60)
        return "\n".join(linhas)

    def _diagnostico(self):
        """Aviso físico conforme a massa."""
        if self.massa_solar < 1e3:
            return ("  ⚠  Buraco negro ESTELAR: espaguetificação (maré)\n"
                    "     destrói qualquer objeto antes do horizonte.")
        if self.massa_solar < 1e8:
            return ("  ℹ  Buraco negro SUPERMASSIVO: maré fraca no\n"
                    "     horizonte — um humano cruza sem sentir nada.")
        return ("  ℹ  Buraco negro ULTRAMASSIVO: maré desprezível\n"
                "     no horizonte. Dilatação temporal enorme.")


# ------------------------------------------------------------------
# Catálogo inicial
# ------------------------------------------------------------------
def catalogo_padrao():
    return [
        BuracoNegro("Gaia BH1 (mais próximo da Terra)", 9.62,  1560),
        BuracoNegro("Cygnus X-1",                       21.2,  7200),
        BuracoNegro("Sagittarius A* (centro da Via Láctea)", 4.3e6, 26000),
        BuracoNegro("M87* (primeiro fotografado)",      6.5e9, 5.3e7),
        BuracoNegro("TON 618 (ultramassivo)",           6.6e10, 1.04e10),
    ]


# ------------------------------------------------------------------
# Interface interativa
# ------------------------------------------------------------------
def cabecalho():
    print("\n" + "═" * 60)
    print("        🌌  CALCULADORA DE BURACOS NEGROS  🌌")
    print("═" * 60)


def listar(buracos):
    print("\n  #   Nome                                    Massa (M☉)")
    print("  " + "-" * 56)
    for i, b in enumerate(buracos, 1):
        print(f"  {i:<2}  {b.nome:<38} {b.massa_solar:.3g}")


def pedir_float(msg, minimo=0.0, padrao=None):
    while True:
        entrada = input(msg).strip().replace(",", ".")
        if entrada == "" and padrao is not None:
            return padrao
        try:
            valor = float(entrada)
            if valor <= minimo:
                print(f"  ⚠  O valor deve ser maior que {minimo}.")
                continue
            return valor
        except ValueError:
            print("  ⚠  Digite um número válido (use ponto ou vírgula).")


def modo_dilatacao(b):
    print(f"\n  Dilatação temporal em {b.nome}")
    print("  Calcula dτ/dt = √(1 − r_s/r) para vários raios.\n")
    print(f"  {'r (×r_s)':<12}{'dτ/dt':<14}{'tempo na Terra p/ 1h no local'}")
    print("  " + "-" * 55)
    for fracao in (100, 10, 2, 1.5, 1.1, 1.01, 1.001, 1.0001):
        r = fracao * b.r_s
        fator = b.dilatacao_temporal(r)
        if fator <= 0:
            continue
        horas_terra = 1 / fator if fator > 0 else float("inf")
        print(f"  {fracao:<12.4g}{fator:<14.6f}{horas_terra:,.2f} h")

    print("\n  Interpretação: quanto mais perto do horizonte,")
    print("  mais devagar o tempo passa para quem está lá.")
    print("  No próprio horizonte (r = r_s), dτ/dt = 0.")


def modo_maré(b):
    print(f"\n  Força de maré em {b.nome}")
    alturas = [(1.8, "ser humano"), (10, "nave pequena"),
               (100, "estrutura grande"), (1000, "asteroide")]
    print(f"\n  {'Altura':<12}{'Objeto':<20}{'Maré (m/s²)':<18}{'em g'}")
    print("  " + "-" * 62)
    for h, nome in alturas:
        forca = b.forca_mare(h)
        print(f"  {h:<12.1f}{nome:<20}{forca:<18.3e}{forca/G_TERRA:.3e}")
    print("\n  Maré > ~10 g por metro já causa espaguetificação.")


def modo_orbita(b):
    print(f"\n  Órbitas em torno de {b.nome}\n")
    print(f"  ISCO (última órbita estável): {b.isco/1000:,.3f} km")
    print(f"  Esfera de fótons:             {b.esfera_fotons/1000:,.3f} km")
    print(f"  Horizonte de eventos:         {b.r_s/1000:,.3f} km")

    r = b.isco
    v = math.sqrt(G * b.M / r)
    periodo = 2 * math.pi * r / v
    print(f"\n  Velocidade orbital na ISCO:   {v/C*100:.1f}% de c")
    print(f"  Período orbital na ISCO:      {b._fmt_tempo(periodo)}")
    print(f"\n  A 1,5 r_s (esfera de fótons), a luz orbita em círculo.")
    print(f"  Dentro dela, nenhuma órbita é possível — só queda.")


def interagir(buracos):
    while True:
        cabecalho()
        listar(buracos)
        print("\n  Opções:")
        print("   [número]  Ver relatório completo de um buraco negro")
        print("   n         Criar novo buraco negro personalizado")
        print("   d         Ver dilatação temporal")
        print("   m         Ver força de maré")
        print("   o         Ver órbitas e ISCO")
        print("   r         Comparar todos (ranking de tamanho)")
        print("   s         Sair")
        escolha = input("\n  > ").strip().lower()

        if escolha == "s":
            print("\n  Até a próxima viagem ao espaço-tempo! 🚀\n")
            return

        if escolha == "n":
            print("\n  Novo buraco negro personalizado")
            nome = input("  Nome: ").strip() or "Buraco Negro Custom"
            massa = pedir_float("  Massa (em massas solares): ", 0)
            dist = pedir_float("  Distância da Terra (anos-luz, 0 se desconhecida): ", -1, padrao=0)
            buracos.append(BuracoNegro(nome, massa, dist))
            print(f"\n  ✓ '{nome}' adicionado ao catálogo.")
            continue

        if escolha == "r":
            print("\n  Ranking de tamanho (raio de Schwarzschild):\n")
            ranking = sorted(buracos, key=lambda x: x.r_s, reverse=True)
            for i, b in enumerate(ranking, 1):
                print(f"  {i}. {b.nome:<40} {b.r_s/1000:>15,.1f} km")
            input("\n  [Enter] para voltar...")
            continue

        if escolha in ("d", "m", "o"):
            try:
                idx = int(input("  Número do buraco negro: ").strip())
                b = buracos[idx - 1]
            except (ValueError, IndexError):
                print("  ⚠  Número inválido.")
                input("  [Enter] para continuar...")
                continue
            if escolha == "d":
                modo_dilatacao(b)
            elif escolha == "m":
                modo_maré(b)
            else:
                modo_orbita(b)
            input("\n  [Enter] para voltar...")
            continue

        # Tenta interpretar como número
        try:
            idx = int(escolha)
            b = buracos[idx - 1]
            print("\n" + b.relatorio())
            input("\n  [Enter] para voltar...")
        except (ValueError, IndexError):
            print("  ⚠  Opção inválida.")
            input("  [Enter] para continuar...")


# ------------------------------------------------------------------
# Ponto de entrada
# ------------------------------------------------------------------
def main():
    buracos = catalogo_padrao()
    try:
        interagir(buracos)
    except (KeyboardInterrupt, EOFError):
        print("\n\n  Encerrado. Até mais! 🌌\n")
        sys.exit(0)


if __name__ == "__main__":
    main()