"""Executa os controles locais em processos independentes e imprime Markdown."""
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parent
tests = [
    "testar_resposta_dispersiva_opal.py",
    "testar_traco_triplo.py",
    "testar_corrente_par.py",
    "testar_separabilidade_fundo.py",
    "testar_dispersao_hidrogenio.py",
    "testar_espectro_mesons.py",
    "testar_dois_pions.py",
    "testar_h_muonio.py",
    "testar_h_muonico.py",
    "testar_casca_proton.py",
    "testar_tres_gargantas.py",
    "testar_duas_escalas_had.py",
    "testar_alpha_temporal.py"
]

if __name__ == "__main__":
    print("# Dispersão — saídas dos controles\n")
    for name in tests:
        result = subprocess.run(
            [sys.executable, "-IB", "-W", "error", "-c",
             "import sys, runpy; sys.path.insert(0, sys.argv[1]); "
             "runpy.run_path(sys.argv[2], run_name='__main__')",
             str(root), str(root / name)],
            capture_output=True, text=True)
        if result.returncode:
            raise SystemExit(name + "\n" + result.stderr)
        print(f"## [{name}](../scripts/dispersao/{name})\n")
        print("~~~text\n" + result.stdout.rstrip() + "\n~~~\n")
