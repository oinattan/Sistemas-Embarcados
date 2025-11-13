Projeto Final - Sistemas Embarcados

Este repositório contém materiais e demos das aulas 12 a 16, mais uma GUI (`main.py`) para facilitar execução e testes no Windows.

Visão geral dos subprojetos
- `Projeto13_RaspberryPi/` — Aplicações e servidor Flask para Raspberry Pi (ex.: monitor de sistema).
- `Projeto14_Arduino/` — Sketch Arduino (`controller.ino`) e um simulador Python (`simulator.py`) para testar comportamento LDR->LED sem hardware.
- `Projeto15_Testing/` — Ferramentas de integração HW-FW: um simulador de firmware TCP (`simulated_device.py`) e uma ferramenta host (`host_tool.py`) para demonstrar técnicas de depuração e integração.

Principais arquivos
- `main.py`: Interface gráfica que abre pastas, README, sketches e inicia simuladores/host tools. Botões úteis:
	- `Run Simulator` e `Run Simulator (Key)` para o `Projeto14_Arduino`.
	- `Start Sim Device`, `Start Host Tool`, `Start Device+Host` para o `Projeto15_Testing`.
- `Projeto14_Arduino/simulator.py`: Simulador CLI do LDR/LED. Modos:
	- `auto`: leituras aleatórias
	- `fixed`: sequência de teste
	- `interactive`: entrada manual
	- `key`: (Windows) escuta teclas — `SPACE`/`t` alterna LED, `q` sai
- `Projeto15_Testing/simulated_device.py`: Simulador TCP que roda um loop de firmware e aceita comandos de depuração (`status`, `pause`, `resume`, `step`, `set gpio ...`, `get adc`, `quit`).
- `Projeto15_Testing/host_tool.py`: Cliente interativo que conecta ao simulador via TCP ou porta serial (`--serial COMx`) usando `pyserial`.

Como usar
1. Executar a GUI (recomendado):

```cmd
cd "d:\UNIC\Sistemas Embarcados\Projeto_Final"
python main.py
```

2. Projeto 14 (simulador LDR/LED):
- Pelo terminal:

```cmd
cd "d:\UNIC\Sistemas Embarcados\Projeto_Final\Projeto14_Arduino"
python simulator.py --mode key --delay 0.2
```

- Pela GUI: clique em `Run Simulator (Key)` na linha do projeto 14. A nova janela do terminal exibirá instruções e aguardará uma tecla; pressione `SPACE`/`t` para alternar LED e `q` para sair.

3. Projeto 15 (integração HW-FW):
- Instale dependências (se usar serial):

```cmd
cd "d:\UNIC\Sistemas Embarcados\Projeto_Final\Projeto15_Testing"
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

- Inicie o simulador (em um terminal):

```cmd
python simulated_device.py --delay 0.5
```

- Em outro terminal, rode o cliente host (TCP):

```cmd
python host_tool.py
```

- Ou rode o cliente em modo serial (se tiver uma porta virtual):

```cmd
python host_tool.py --serial COM6 --baud 115200
```

Recursos e extensões possíveis
- Use SimulIDE ou Tinkercad para simulações gráficas do `controller.ino`.
- Posso adicionar um bridge TCP<->COM para usar o `simulated_device.py` com ferramentas seriais sem portas virtuais.
- Posso automatizar a criação/instalação de `.venv` via GUI.

Contribuições
- Este repositório é um material didático. Sinta-se livre para adaptar os simuladores, escrever testes automatizados, ou pedir funcionalidades adicionais para suas necessidades de artigo.

Se quiser, eu formulo o README como base para um artigo (texto corrido com seções: introdução, metodologia, resultados, conclusões). Quer que eu gere isso também?
