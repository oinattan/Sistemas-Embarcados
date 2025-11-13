# Projeto 15 - Integração HW-FW: Técnicas de Depuração (Simulação)

Objetivo: fornecer um simulador que imite um firmware simples (loop principal + periféricos) e uma ferramenta host para demonstrar técnicas básicas de depuração e integração.

Descrição
- `simulated_device.py`: servidor TCP que simula um microcontrolador rodando um loop de firmware. Expõe comandos de depuração (pause, resume, step, status, set gpio, get adc) por socket.
- `host_tool.py`: cliente interativo que conecta ao simulador e envia comandos (útil para testar integração e fluxos de depuração).

Por que isso é útil
- Simula interação HW-FW sem hardware real.
- Demonstra conceitos: pausa/step do firmware, leitura de periféricos (ADC), controle de GPIO, logging e monitoramento remoto.

Requisitos
- Python 3.8+

Como rodar
1. Abra um terminal em `Projeto15_Testing`:

```cmd
cd "d:\UNIC\Sistemas Embarcados\Projeto_Final\Projeto15_Testing"
python -m venv .venv
.venv\Scripts\activate
python simulated_device.py
```

2. Em outro terminal (ou na mesma máquina), rode a ferramenta host:

```cmd
cd "d:\UNIC\Sistemas Embarcados\Projeto_Final\Projeto15_Testing"
.venv\Scripts\activate
python host_tool.py
```

Comandos úteis (no cliente):
- `status` — mostra estado do firmware (led/gpio, last adc, running/paused)
- `pause` — pausa o loop do firmware
- `resume` — retoma o loop
- `step` — executa uma iteração do loop quando pausado
- `set gpio <name> <on|off>` — altera estado GPIO (simulado)
- `get adc` — retorna leitura ADC atual
- `quit` — fecha conexão do cliente (o simulador continua rodando até Ctrl+C)

Exemplos de uso
- Teste de fluxo: conectar host -> `status` -> `pause` -> `set gpio LED on` -> `step` -> `status` -> `resume`

Posso estender:
- Adicionar um modo gráfico simples (web) para monitoramento
- Persistir logs em arquivo
- Simular comunicação serial (pyserial) em vez de TCP
