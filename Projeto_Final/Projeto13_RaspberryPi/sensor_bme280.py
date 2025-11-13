import time
import random

def read_sensor():
    """Tenta ler BME280 (I2C) ou DHT22; se não disponíveis, retorna valores simulados.

    Retorna dict: { 'temperature': float, 'humidity': float, 'pressure': float|None }
    """
    # Tenta BME280 (CircuitPython)
    try:
        import board
        import busio
        from adafruit_bme280 import basic as adafruit_bme280

        i2c = busio.I2C(board.SCL, board.SDA)
        sensor = adafruit_bme280.Adafruit_BME280_I2C(i2c)
        return {
            'temperature': round(sensor.temperature, 2),
            'humidity': round(sensor.relative_humidity, 2) if hasattr(sensor, 'relative_humidity') else None,
            'pressure': round(sensor.pressure, 2)
        }
    except Exception:
        pass

    # Tenta DHT (Adafruit_DHT)
    try:
        import Adafruit_DHT

        DHT_SENSOR = Adafruit_DHT.DHT22
        DHT_PIN = 4  # altere conforme fiação
        humidity, temperature = Adafruit_DHT.read_retry(DHT_SENSOR, DHT_PIN)
        if humidity is not None and temperature is not None:
            return {
                'temperature': round(temperature, 2),
                'humidity': round(humidity, 2),
                'pressure': None
            }
    except Exception:
        pass

    # Simulação (fallback)
    t = 20.0 + random.uniform(-2.0, 2.0)
    h = 50.0 + random.uniform(-10.0, 10.0)
    p = 1013.0 + random.uniform(-5.0, 5.0)
    return {'temperature': round(t, 2), 'humidity': round(h, 2), 'pressure': round(p, 2)}
