"""
Cliente host simples para interagir com `simulated_device.py`.

Abre conexão TCP com o simulador e permite enviar comandos interativamente.
"""

import socket
import argparse

HOST = '127.0.0.1'
PORT = 8765


def run_client(host=HOST, port=PORT, serial_port=None, baud=115200):
    if serial_port:
        # Try to use pyserial for serial communication
        try:
            import serial
        except Exception:
            print('pyserial não encontrado. Instale com: pip install pyserial')
            return

        try:
            ser = serial.Serial(serial_port, baudrate=baud, timeout=1)
            print(f'Connected to serial {serial_port} @ {baud}')
        except Exception as e:
            print('Erro abrindo porta serial:', e)
            return

        try:
            while True:
                cmd = input('> ')
                if not cmd:
                    continue
                ser.write((cmd + '\n').encode('utf-8'))
                # read a line response
                resp = ser.readline()
                if not resp:
                    print('<no response>')
                else:
                    print(resp.decode('utf-8'), end='')
                if cmd.strip().lower() == 'quit':
                    print('Closing serial client')
                    ser.close()
                    return
        except KeyboardInterrupt:
            print('\nInterrupted, closing')
            ser.close()
            return

    else:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.connect((host, port))
            print(f"Connected to {host}:{port}")
            # receive welcome
            data = s.recv(4096)
            print(data.decode('utf-8'), end='')
            try:
                while True:
                    cmd = input('> ')
                    if not cmd:
                        continue
                    s.sendall((cmd + '\n').encode('utf-8'))
                    # read response until newline
                    resp = b''
                    while not resp.endswith(b'\n'):
                        chunk = s.recv(4096)
                        if not chunk:
                            print('Server closed')
                            return
                        resp += chunk
                    print(resp.decode('utf-8'), end='')
                    if cmd.strip().lower() == 'quit':
                        print('Closing client')
                        return
            except KeyboardInterrupt:
                print('\nInterrupted, closing')


def _cli():
    parser = argparse.ArgumentParser(description='Host tool for SimulatedDevice')
    parser.add_argument('--host', default=HOST)
    parser.add_argument('--port', type=int, default=PORT)
    parser.add_argument('--serial', default=None, help='Use serial port instead of TCP (e.g., COM3)')
    parser.add_argument('--baud', type=int, default=115200, help='Baudrate for serial mode')
    args = parser.parse_args()
    run_client(host=args.host, port=args.port, serial_port=args.serial, baud=args.baud)


if __name__ == '__main__':
    _cli()
