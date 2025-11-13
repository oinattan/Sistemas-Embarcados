# Projeto 14 - Arduino/PIC: Controlador de Ambiente Automatizado

Objetivo: ler um sensor LDR e controlar um LED ou relé com base em um limiar configurável.

Conteúdo do diretório:
- `controller.ino` - sketch Arduino pronto para carregar

Fiação básica:
- LDR em divisor de tensão: LDR -> A0 (via resistor para GND). Use 10k como referência.
- LED: pino digital 13 (com resistor 220Ω) ou módulo relé no pino 8.

Uso:
1. Abra `controller.ino` no Arduino IDE.
2. Faça upload para o Arduino Uno/Nano.
3. Abra o Monitor Serial (9600 baud) para ver leituras e depuração.

Simulação no Windows (sem hardware)
----------------------------------

Adicionei um simulador em Python `simulator.py` que imita leituras do LDR e controla virtualmente um LED/relé.

Como executar (cmd.exe):

```
cd "d:\UNIC\Sistemas Embarcados\Projeto_Final\Projeto14_Arduino"
python -m venv .venv
.venv\Scripts\activate
python simulator.py --mode auto --iterations 50 --threshold 600 --delay 0.05
```

Opções rápidas:
- `--mode`: `auto` (aleatório), `fixed` (sequência teste), `interactive` (entrada manual)
- `--iterations`: número de leituras
- `--threshold`: limiar analógico (0-1023)
- `--delay`: atraso entre leituras em segundos (0 para saída rápida)

Alternativas de simulação visual:
- SimulIDE (aplicativo Windows) ou Tinkercad Circuits (web) permitem montar circuito LDR+LED e rodar o sketch `controller.ino` com interface gráfica.

Se quiser, posso gerar um exemplo de circuito para SimulIDE ou instruções passo-a-passo para usar o Tinkercad.
