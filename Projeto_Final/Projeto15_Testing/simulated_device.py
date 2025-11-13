"""
Simulador simples de dispositivo/firmware para Projeto15.

Funcionalidades:
- Roda um loop de firmware (periodicamente atualiza ADC, processa lógica simples)
- Exponhe um servidor TCP para comandos de depuração:
    status, pause, resume, step, set gpio <name> <on|off>, get adc, quit

O objetivo é demonstrar técnicas de depuração e integração sem hardware.
"""

import socket
import threading
import time
import argparse
from collections import defaultdict

HOST = '127.0.0.1'
PORT = 8765


class SimulatedDevice:
    def __init__(self, loop_delay=0.5):
        self.loop_delay = loop_delay
        self.running = True
        self.paused = False
        self.step_once = False
        self.adc_value = 0
        self.adc_dir = 1
        self.gpios = defaultdict(lambda: False)
        self.lock = threading.Lock()
        self._stop = threading.Event()

    def firmware_loop(self):
        i = 0
        while not self._stop.is_set():
            with self.lock:
                if self.paused and not self.step_once:
                    # waiting while paused
                    time.sleep(0.1)
                    continue

                # simulate ADC ramp
                self.adc_value += self.adc_dir * 20
                if self.adc_value >= 1023:
                    self.adc_value = 1023
                    self.adc_dir = -1
                elif self.adc_value <= 0:
                    self.adc_value = 0
                    self.adc_dir = 1

                # simple logic: if ADC high, set a gpio flag
                if self.adc_value > 700:
                    self.gpios['ALARM'] = True
                else:
                    self.gpios['ALARM'] = False

                # clear step flag after executing one cycle
                if self.step_once:
                    self.step_once = False

            i += 1
            time.sleep(self.loop_delay)

    def process_command(self, cmd: str):
        cmd = cmd.strip()
        if not cmd:
            return 'OK'
        parts = cmd.split()
        cmd0 = parts[0].lower()
        if cmd0 == 'status':
            with self.lock:
                return f"running={not self.paused}, adc={self.adc_value}, gpios={dict(self.gpios)}"
        if cmd0 == 'pause':
            with self.lock:
                self.paused = True
            return 'paused'
        if cmd0 == 'resume':
            with self.lock:
                self.paused = False
            return 'resumed'
        if cmd0 == 'step':
            with self.lock:
                if self.paused:
                    self.step_once = True
                    # briefly unpause to allow one iteration
                    # the loop clears step_once
                    return 'stepped'
                else:
                    return 'not paused'
        if cmd0 == 'set' and len(parts) >= 4 and parts[1].lower() == 'gpio':
            name = parts[2]
            val = parts[3].lower()
            with self.lock:
                self.gpios[name] = (val in ('1', 'on', 'true', 'yes'))
            return f"gpio {name} set to {self.gpios[name]}"
        if cmd0 == 'get' and len(parts) >= 2 and parts[1].lower() == 'adc':
            with self.lock:
                return str(self.adc_value)
        if cmd0 == 'quit':
            return 'bye'
        return 'unknown command'


def client_thread(conn, addr, dev: SimulatedDevice):
    conn.sendall(b"Welcome to SimulatedDevice. Type 'help' for commands.\n")
    try:
        with conn:
            while True:
                conn.sendall(b"> ")
                data = b''
                # read up to newline
                while not data.endswith(b"\n"):
                    chunk = conn.recv(1024)
                    if not chunk:
                        return
                    data += chunk
                cmd = data.decode('utf-8').strip()
                if cmd.lower() == 'help':
                    conn.sendall(b"commands: status, pause, resume, step, set gpio <name> <on|off>, get adc, quit\n")
                    continue
                resp = dev.process_command(cmd)
                conn.sendall((resp + "\n").encode('utf-8'))
                if resp == 'bye':
                    return
    except Exception:
        return


def run_server(host=HOST, port=PORT, loop_delay=0.5):
    dev = SimulatedDevice(loop_delay=loop_delay)
    fw = threading.Thread(target=dev.firmware_loop, daemon=True)
    fw.start()

    print(f"SimulatedDevice listening on {host}:{port}")
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        s.bind((host, port))
        s.listen(1)
        try:
            while True:
                conn, addr = s.accept()
                print(f"Client connected: {addr}")
                t = threading.Thread(target=client_thread, args=(conn, addr, dev), daemon=True)
                t.start()
        except KeyboardInterrupt:
            print("Shutting down simulated device...")
            dev._stop.set()


def _cli():
    parser = argparse.ArgumentParser(description='Simulated device for Projeto15')
    parser.add_argument('--host', default=HOST)
    parser.add_argument('--port', type=int, default=PORT)
    parser.add_argument('--delay', type=float, default=0.5, help='firmware loop delay (s)')
    args = parser.parse_args()
    run_server(host=args.host, port=args.port, loop_delay=args.delay)


if __name__ == '__main__':
    _cli()
