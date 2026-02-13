from sensor_reading import SensorReading, TemperatureFormat


class SensorReadings:
    """
    Collection of sensor readings.
    Only stores the last values based on the provided max_size
    """
    temperature_format = TemperatureFormat.FAHRENHEIT
    readings: list[SensorReading] = []
    max_size: int = 0

    def __init__(self, max_size: int) -> None:
        """
        Initializes the sensor readings with a max size

        :param max_size: the maximum number of readings to keep
        :type max_size: int
        """
        assert (max_size > 0)
        self.max_size = max_size

    def insert(self, reading: SensorReading):
        """
        Inserts a new reading, discarding the oldest if necessary

        :param reading: the new reading
        :type reading: SensorReading
        """
        match self.temperature_format:
            case TemperatureFormat.FAHRENHEIT:
                reading.to_fahrenheit()
            case TemperatureFormat.CELCIUS:
                reading.to_celcius()

        self.readings.append(reading)
        if len(self.readings) > self.max_size:
            self.readings.pop(0)

    def average_temperature(self) -> float:
        """
        Calculates the average temperature of the readings

        :return: the average temperature, or 0 if there are no readings
        :rtype: float
        """
        sum: float = 0
        for reading in self.readings:
            sum += reading.temperature

        if len(self.readings) == 0:
            return 0
        else:
            return sum/len(self.readings)

    def max_temperature(self) -> float:
        """
        Determines the maximum temperature reading

        :return: the maximum temperature value, or -infinity if there are no readings
        :rtype: float
        """
        max_temp = float("-inf")
        for reading in self.readings:
            max_temp = max(max_temp, reading.temperature)

        return max_temp

    def min_temperature(self) -> float:
        """
        Determines the minimum temperature reading

        :return: the minimum temperature value or infinity if there are no readings
        :rtype: float
        """
        min_temp = float("inf")
        for reading in self.readings:
            min_temp = min(min_temp, reading.temperature)

        return min_temp

    def average_humidity(self) -> float:
        """
        Calculates the average humidity of the readings

        :return: the average humidity, or 0 if there are no readings
        :rtype: float
        """
        sum: float = 0
        for reading in self.readings:
            sum += reading.humidity

        if len(self.readings) == 0:
            return 0
        else:
            return sum/len(self.readings)

    def max_humidity(self) -> float:
        """
        Determines the maximum humidity reading

        :return: the maximum humidity value, or -infinity if there are no readigns
        :rtype: float
        """
        max_humidity = float("-inf")
        for reading in self.readings:
            max_humidity = max(max_humidity, reading.humidity)

        return max_humidity

    def min_humidity(self) -> float:
        """
        Determines the minimum humidity reading

        :return: the minimum humidity value or infinity if there are no readings
        :rtype: float
        """
        min_humidity = float("inf")
        for reading in self.readings:
            min_humidity = min(min_humidity, reading.humidity)

        return min_humidity

    def toggle_format(self):
        """
        Changes the current temperature unit, updating all values accordingly
        """
        match self.temperature_format:
            case TemperatureFormat.FAHRENHEIT:
                self.to_celcius()
            case TemperatureFormat.CELCIUS:
                self.to_fahrenheit()

    def to_celcius(self):
        """
        Switches to Celcius if not already
        """
        if self.temperature_format == TemperatureFormat.FAHRENHEIT:
            for reading in self.readings:
                reading.to_celcius()

            self.temperature_format = TemperatureFormat.CELCIUS

    def to_fahrenheit(self):
        """
        Switches to Fahrenheit if not already
        """
        if self.temperature_format == TemperatureFormat.CELCIUS:
            for reading in self.readings:
                reading.to_fahrenheit()

            self.temperature_format = TemperatureFormat.FAHRENHEIT

    def to_axes(self) -> tuple[list[float], list[float]]:
        """
        Returns the temperatures and humidities as a tuple of list for viewing on a graph

        :return: tuple of temperature list and humidity list for viewing on a graph 
        :rtype: tuple[list[float], list[float]]
        """
        temperature_readings: list[float] = []
        humidity_readings: list[float] = []
        for reading in self.readings:
            temperature_readings.append(reading.temperature)
            humidity_readings.append(reading.humidity)

        return temperature_readings, humidity_readings
