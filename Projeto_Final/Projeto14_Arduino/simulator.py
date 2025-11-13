"""
Simulador simples do sketch `controller.ino` para execução no Windows (ou qualquer OS).

Funcionalidade:
- Simula leituras de um LDR (0-1023)
- Aplica um limiar configurável e mostra estado do LED/relé
- Modo interativo, automático (aleatório) ou sequência fixa

Uso (ex.):
  python simulator.py --mode auto --iterations 50 --threshold 600 --delay 0.1

Também exporta `run_simulation()` para uso por outros scripts/tests.
"""

import time
import random
import argparse
from typing import List, Tuple


def evaluate_reading(reading: int, threshold: int) -> bool:
    """Retorna True se LED/relé deve ficar ligado (leitura >= threshold)."""
    return reading >= threshold


def run_simulation(iterations: int = 20, mode: str = "auto", threshold: int = 512, delay: float = 0.2) -> List[Tuple[int, bool]]:
    """Executa a simulação e retorna lista de (reading, led_on).

    modes:
      - auto: leituras aleatórias entre 0 e 1023
      - fixed: sequência crescente/decrescente para testar limiar
      - interactive: entrada por prompt (enter gera leitura aleatória)
      - key: modo em tempo-real que escuta teclas (Windows) — pressione SPACE para alternar LED, 'q' para sair

    Retorno:
      - Para `key` o retorno contém as leituras geradas até a saída.
    """
    results = []

    # modo especial: key (escuta tecla para alternar LED)
    if mode == "key":
        try:
            import msvcrt
        except Exception:
            print("Modo 'key' só é totalmente suportado no Windows. Caindo para modo 'interactive'.")
            mode = "interactive"
        else:
            # Mostra instruções iniciais claras para o usuário no console
            print("--- Simulador (mode=key) ---")
            print("Press SPACE ou 't' para alternar o LED (ON/OFF).")
            print("Press 'q' para sair do simulador.")
            print("Pressione qualquer tecla para começar...")
            try:
                # aguarda uma tecla inicial para não pular mensagens
                if msvcrt.kbhit():
                    # limpa buffer
                    while msvcrt.kbhit():
                        msvcrt.getch()
                msvcrt.getch()
            except Exception:
                # se algo falhar, prosseguir sem travar
                pass

    led_on = False
    i = 0
    while True:
        if mode == "auto":
            reading = random.randint(0, 1023)
        elif mode == "fixed":
            phase = (i % 40)
            if phase < 20:
                reading = int((phase / 19) * 1023)
            else:
                reading = int(((40 - phase) / 19) * 1023)
        elif mode == "interactive":
            try:
                raw = input(f"Leitura {i+1}/{iterations} (0-1023, enter para aleatório): ")
            except EOFError:
                raw = ""
            if raw.strip() == "":
                reading = random.randint(0, 1023)
            else:
                try:
                    reading = max(0, min(1023, int(raw)))
                except ValueError:
                    reading = random.randint(0, 1023)
        elif mode == "key":
            # gera leitura periódica, mas escuta tecla para alternar estado do LED
            reading = random.randint(0, 1023)
            # checa tecla sem bloquear
            try:
                if msvcrt.kbhit():
                    ch = msvcrt.getch()
                    # toggles on SPACE or 't'
                    if ch in (b' ', b't', b'T'):
                        led_on = not led_on
                        print(f"--> Toggle via tecla: LED agora {'ON' if led_on else 'OFF'}")
                    # quit on 'q' or Ctrl+C
                    elif ch in (b'q', b'Q'):
                        print("Saindo via tecla 'q'")
                        break
            except Exception:
                pass
        else:
            raise ValueError(f"Modo desconhecido: {mode}")

        # Quando não estamos no modo 'key', avaliamos led com base no limiar
        if mode != "key":
            led_on = evaluate_reading(reading, threshold)

        state = "ON" if led_on else "OFF"
        print(f"LDR: {reading:4d}  ->  {'LED/RELE ' + state}")
        results.append((reading, led_on))

        i += 1
        # condição de parada pelo número de iterações (se >0)
        if iterations and iterations > 0 and i >= iterations:
            break

        if delay > 0:
            time.sleep(delay)

    return results


def _cli():
    parser = argparse.ArgumentParser(description="Simulador do Projeto14 (LDR -> LED/relé)")
    parser.add_argument("--mode", choices=["auto", "fixed", "interactive", "key"], default="auto",
                        help="Modo de operação: auto (aleatório), fixed (rampa), interactive (entrada manual), key (teclas, Windows)")
    parser.add_argument("--iterations", type=int, default=20)
    parser.add_argument("--threshold", type=int, default=512)
    parser.add_argument("--delay", type=float, default=0.2, help="Delay entre leituras (s). Use 0 para saída rápida)")
    args = parser.parse_args()
    run_simulation(iterations=args.iterations, mode=args.mode, threshold=args.threshold, delay=args.delay)


if __name__ == "__main__":
    _cli()