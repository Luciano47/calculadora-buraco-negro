#!/usr/bin/env python3
"""Prova da pasta calculo buraco negro: roda os 5 programas."""
import subprocess, sys
def roda(cmd, entrada=''):
    r = subprocess.run(cmd, input=entrada, capture_output=True, text=True, timeout=60)
    return r.returncode, r.stdout + r.stderr
checks = []
rc, out = roda([sys.executable, 'calculadora_buraco_negro.py', '--teste'])
checks.append(('calculadora 6/6', rc == 0 and '6/6' in out))
for arq, marca in [('calculo_fisico_buraco_negro.py', 'Gaia BH1'),
                   ('calculo2_buraco_negro.py', 'Sagittarius'),
                   ('calculo_buraco_negro.py', 'TON 618')]:
    rc, out = roda([sys.executable, arq])
    checks.append((arq + ' roda', rc == 0 and marca in out))
rc, out = roda([sys.executable, 'calculo_buraco_negro_interativo.py'], '1\n\nr\n\ns\n')
checks.append(('interativo relatorio+ranking', rc == 0 and '28' in out and 'Ranking' in out or 'TON 618' in out))
rc, out = roda([sys.executable, 'calculo_buraco_negro_interativo.py'], 'n\nMeuBN\n10\n100\ns\n')
checks.append(('interativo cria personalizado', rc == 0 and 'MeuBN' in out))
for nome, ok in checks: print(('ok - ' if ok else 'FALHOU - ') + nome)
aprovadas = sum(ok for _, ok in checks)
print(f'OK - {aprovadas}/{len(checks)} verificacoes aprovadas')
sys.exit(0 if aprovadas == len(checks) else 1)
