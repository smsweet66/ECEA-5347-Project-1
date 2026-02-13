import random

from sensor_reading import SensorReading, TemperatureFormat


class PseudoSensor:
    """
    Acts as a fake temperature and humidity sensor that generates pseudo random readings
    """
    _temperature_samples: list[float] = [-20, -10, 0, 10, 30, 50, 70, 80, 90, 80, 60, 40, 20, 10, 0, -10]
    _temperature_sample_index: int = 0
    _temperature_value: float = 0

    _humidity_samples: list[float] = [0, 20, 20, 40, 40, 60, 60, 80, 80, 90, 70, 70, 50, 50, 30, 30, 10, 10]
    _humidity_sample_index: int = 0
    _humidity_value: float = 0

    def __init__(self):
        """
        Initializes the sensor
        """
        self._temperature_value = self._temperature_samples[self._temperature_sample_index]
        self._humidity_value = self._humidity_samples[self._humidity_sample_index]

    def capture_reading(self) -> SensorReading:
        """
        Generates a random temperature and humidity value, and returns it as a reading

        :return: a sensor reading with a temperature value, a humidity value, and a timestamp
        :rtype: SensorReading
        """
        self._temperature_value = self._temperature_samples[self._temperature_sample_index] + random.uniform(0, 10)
        self._temperature_sample_index = (self._temperature_sample_index + 1) % len(self._temperature_samples)

        self._humidity_value = self._humidity_samples[self._humidity_sample_index] + random.uniform(0, 10)
        self._humidity_sample_index = (self._humidity_sample_index + 1) % len(self._humidity_samples)

        return SensorReading(self._temperature_value, TemperatureFormat.FAHRENHEIT, self._humidity_value)
