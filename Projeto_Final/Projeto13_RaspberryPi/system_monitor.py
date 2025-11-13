import time
import threading
try:
    import psutil
except Exception:
    psutil = None
import random
from collections import deque

_net_prev = None
_net_lock = threading.Lock()
_disk_prev = None
_disk_lock = threading.Lock()
_cpu_samples = deque(maxlen=10)
_cpu_lock = threading.Lock()


def _cpu_sampler():
    """Thread que amostra a CPU periodicamente para obter valores mais realistas."""
    if psutil is None:
        return
    while True:
        try:
            # bloqueante por 0.5s para medir uso real
            val = psutil.cpu_percent(interval=0.5)
            with _cpu_lock:
                _cpu_samples.append(val)
        except Exception:
            pass


# iniciar sampler em background quando possível
if psutil is not None:
    t = threading.Thread(target=_cpu_sampler, daemon=True)
    t.start()

def _get_net_rates():
    global _net_prev
    now = time.time()
    if psutil is None:
        # Simulação
        return {
            'bytes_sent': 0,
            'bytes_recv': 0,
            'bytes_sent_per_sec': round(random.uniform(0, 10000), 1),
            'bytes_recv_per_sec': round(random.uniform(0, 10000), 1),
        }

    with _net_lock:
        counters = psutil.net_io_counters()
        if _net_prev is None:
            _net_prev = (now, counters.bytes_sent, counters.bytes_recv)
            return {'bytes_sent': counters.bytes_sent, 'bytes_recv': counters.bytes_recv, 'bytes_sent_per_sec': 0.0, 'bytes_recv_per_sec': 0.0}
        prev_time, prev_sent, prev_recv = _net_prev
        dt = now - prev_time if now - prev_time > 0 else 1.0
        sent_rate = (counters.bytes_sent - prev_sent) / dt
        recv_rate = (counters.bytes_recv - prev_recv) / dt
        _net_prev = (now, counters.bytes_sent, counters.bytes_recv)
        return {'bytes_sent': counters.bytes_sent, 'bytes_recv': counters.bytes_recv, 'bytes_sent_per_sec': round(sent_rate, 1), 'bytes_recv_per_sec': round(recv_rate, 1)}


def get_system_metrics():
    """Retorna um dict com métricas: cpu_percent, memory, disk, net."""
    if psutil is None:
        # Simulação simples
        return {
            'cpu_percent': round(random.uniform(1, 30), 1),
            'memory': {'total': None, 'used': None, 'percent': round(random.uniform(20, 70), 1)},
            'disk': {'total': None, 'used': None, 'percent': round(random.uniform(10, 80), 1)},
            'net': _get_net_rates(),
        }

    # Tenta usar média móvel das amostras coletadas pelo sampler para maior estabilidade
    cpu = None
    try:
        with _cpu_lock:
            if len(_cpu_samples) > 0:
                cpu = round(sum(_cpu_samples) / len(_cpu_samples), 1)
    except Exception:
        cpu = None
    if cpu is None:
        try:
            cpu = psutil.cpu_percent(interval=0.1)
        except Exception:
            cpu = psutil.cpu_percent(interval=None)
    vm = psutil.virtual_memory()
    # usa a partição raiz
    try:
        du = psutil.disk_usage('/')
    except Exception:
        # fallback Windows C:\
        try:
            du = psutil.disk_usage('C:\\')
        except Exception:
            du = None
    # calcular taxas de I/O de disco (read/write bytes por segundo)
    global _disk_prev
    try:
        with _disk_lock:
            dio = psutil.disk_io_counters()
            if _disk_prev is None:
                _disk_prev = (time.time(), dio.read_bytes, dio.write_bytes)
                disk_rates = {'read_bytes_per_sec': 0.0, 'write_bytes_per_sec': 0.0}
            else:
                prev_time, prev_read, prev_write = _disk_prev
                now = time.time()
                dt = now - prev_time if now - prev_time > 0 else 1.0
                read_rate = (dio.read_bytes - prev_read) / dt
                write_rate = (dio.write_bytes - prev_write) / dt
                _disk_prev = (now, dio.read_bytes, dio.write_bytes)
                disk_rates = {'read_bytes_per_sec': round(read_rate, 1), 'write_bytes_per_sec': round(write_rate, 1)}
    except Exception:
        disk_rates = {'read_bytes_per_sec': 0.0, 'write_bytes_per_sec': 0.0}

    disk_info = {'total': du.total if du else None, 'used': du.used if du else None, 'percent': round(du.percent, 1) if du else None}
    mem_info = {'total': vm.total, 'used': vm.used, 'percent': round(vm.percent, 1)}
    net_info = _get_net_rates()

    return {
        'cpu_percent': cpu,
        'memory': mem_info,
        'disk': {**disk_info, **disk_rates},
        'net': net_info,
    }
