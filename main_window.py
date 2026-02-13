from PyQt5.QtCore import QTimer
from PyQt5.QtGui import QDoubleValidator
from PyQt5.QtWidgets import QMainWindow, QPushButton, QVBoxLayout, QHBoxLayout, QWidget, QLabel, QLineEdit

from display_state import DisplayMode, DisplayState
from mpl_canvas import MplCanvas
from pseudo_sensor import PseudoSensor
from sensor_readings import SensorReadings


class MainWindow(QMainWindow):
    """
    Handles all logic for implementing project 1.
    Contains buttons for each possible user action and two text
    fields for alarm values for temperature and humidity.
    """
    _display_state = DisplayState()
    _pseudo_sensor = PseudoSensor()

    def __init__(self):
        """
        Initializes all the buttons and other QT elements for
        project 1 and arranges them in a grid layout
        """
        super().__init__()

        self._sensor_readings = SensorReadings(10)

        self._temperature_alarm_field = QLineEdit()
        self._humidity_alarm_field = QLineEdit()
        self._temperature_format_button = QPushButton("Change Temperature Format")
        self._single_reading_button = QPushButton("Take Reading")
        self._ten_readings_button = QPushButton("Take Ten Readings")
        self._calculation_button = QPushButton("View Statistics")

        self._temperature_alarm_output = QLabel()
        self._humidity_alarm_output = QLabel()
        self._command_display = QWidget()
        self._no_command_display = QLabel()
        self._information_display = QLabel()
        self._ten_readings_display = MplCanvas()

        self.setWindowTitle("Project 1")

        self._temperature_alarm_field.setPlaceholderText("Temperature Alarm Value")
        self._temperature_alarm_field.setValidator(QDoubleValidator())
        self._temperature_alarm_field.setMaximumSize(200, 50)
        self.show()

        self._humidity_alarm_field.setPlaceholderText("Humidity Alarm Value")
        self._humidity_alarm_field.setValidator(QDoubleValidator())
        self._humidity_alarm_field.setMaximumSize(200, 50)
        self.show()

        self._temperature_format_button.setMaximumSize(200, 100)
        self._temperature_format_button.clicked.connect(lambda: self._sensor_readings.toggle_format())
        self._temperature_format_button.show()

        self._single_reading_button.setMaximumSize(200, 100)
        self._single_reading_button.clicked.connect(lambda: self.update_mode(DisplayMode.READ_SINGLE))
        self._single_reading_button.show()

        self._ten_readings_button.setCheckable(True)
        self._ten_readings_button.setMaximumSize(200, 100)
        self._ten_readings_button.clicked.connect(lambda: self.update_mode(DisplayMode.READ_TEN))
        self._ten_readings_button.show()

        self._calculation_button.setMaximumSize(200, 100)
        self._calculation_button.clicked.connect(lambda: self.update_mode(DisplayMode.DISPLAY_AVERAGE))
        self._calculation_button.show()

        self._temperature_alarm_output.setMaximumSize(1000, 50)

        self._humidity_alarm_output.setMaximumSize(1000, 50)

        self._command_display.setMaximumSize(1000, 1000)
        self._command_display.show()

        self._no_command_display.setText("No Command In Progress")
        self._no_command_display.setParent(self._command_display)
        self._no_command_display.show()

        self._information_display.setParent(self._command_display)

        self._ten_readings_display.setParent(self._command_display)  # type: ignore
        self._ten_readings_display.axes.set_xlabel("Temperature")  # type: ignore
        self._ten_readings_display.axes.set_ylabel("Humidity: %")  # type: ignore

        button_layout = QVBoxLayout()
        button_layout.addWidget(self._temperature_alarm_field)
        button_layout.addWidget(self._humidity_alarm_field)
        button_layout.addWidget(self._temperature_format_button)
        button_layout.addWidget(self._single_reading_button)
        button_layout.addWidget(self._ten_readings_button)
        button_layout.addWidget(self._calculation_button)

        display_layout = QVBoxLayout()
        display_layout.addWidget(self._temperature_alarm_output)
        display_layout.addWidget(self._humidity_alarm_output)
        display_layout.addWidget(self._command_display)

        layout = QHBoxLayout()
        layout.addLayout(button_layout)
        layout.addLayout(display_layout)

        central_widget = QWidget()
        central_widget.setLayout(layout)
        central_widget.setFixedSize(900, 600)
        central_widget.show()

        self.setCentralWidget(central_widget)

        self.show()

        self._timer = QTimer()
        self._timer.setInterval(50)
        self._timer.timeout.connect(self.handle_current_mode)
        self._timer.start()

        self._readings_timer = QTimer()
        self._readings_timer.setInterval(1000)
        self._readings_timer.setSingleShot(True)
        self._readings_timer.timeout.connect(
            lambda: self._sensor_readings.insert(self._pseudo_sensor.capture_reading()))

    def update_mode(self, display_mode: DisplayMode):
        """
        Sets the current mode of operation for the main window

        :param display_mode: The new display mode
        :type display_mode: DisplayMode
        """
        if self._display_state.in_progress:
            print("Command In Progress!")
        else:
            self._display_state.display_mode = display_mode
            self._display_state.in_progress = True
            match self._display_state.display_mode:
                case DisplayMode.READ_TEN:
                    self._sensor_readings.readings.clear()
                case _:
                    pass

    def handle_mode_none(self):
        """
        Handler function for before the user selects an action
        """
        self._information_display.hide()
        self._ten_readings_display.hide()  # type: ignore

        self._no_command_display.show()
        self._display_state.in_progress = False

    def handle_mode_single_reading(self):
        """
        Handler function for displaying a single sensor reading
        """
        if self._display_state.in_progress:
            self._sensor_readings.insert(self._pseudo_sensor.capture_reading())

        self._information_display.setText(f"{self._sensor_readings.readings[-1]}")
        self._display_state.in_progress = False

        self._no_command_display.hide()
        self._ten_readings_display.hide()  # type: ignore

        self._information_display.show()

    def handle_mode_ten_readings(self):
        """
        Handler function for displaying ten sensor readings in a scatter plot
        """
        if self._display_state.in_progress and not self._readings_timer.isActive() and len(self._sensor_readings.readings) < self._sensor_readings.max_size:
            self._readings_timer.start()

        x, y = self._sensor_readings.to_axes()
        self._ten_readings_display.axes.clear()
        self._ten_readings_display.axes.scatter(x, y)  # type: ignore
        self._ten_readings_display.axes.set_xlabel(  # type: ignore
            f"Temperature {self._sensor_readings.temperature_format.value}")
        self._ten_readings_display.axes.set_ylabel("Humidity: %")  # type: ignore
        self._ten_readings_display.draw()

        if len(self._sensor_readings.readings) >= self._sensor_readings.max_size:
            self._ten_readings_button.setChecked(False)
            self._display_state.in_progress = False

        self._no_command_display.hide()
        self._information_display.hide()

        self._ten_readings_display.show()  # type: ignore

    def handle_mode_calculations(self):
        """
        Handler function for displaying the average, min, and max temperature and humidity values of the last ten readings
        """
        self._information_display.setText(f"""
            Average Temperature: {self._sensor_readings.average_temperature():.4f}° {self._sensor_readings.temperature_format}
            Minimum Temperature: {self._sensor_readings.min_temperature():.4f}° {self._sensor_readings.temperature_format}
            Maximum Temperature: {self._sensor_readings.max_temperature():.4f}° {self._sensor_readings.temperature_format}

            Average Humidity: {self._sensor_readings.average_humidity():.4f}%
            Minimum Humidity: {self._sensor_readings.min_humidity():.4f}%
            Maximum Humidity: {self._sensor_readings.max_humidity():.4f}%
        """)
        self._display_state.in_progress = False

        self._no_command_display.hide()
        self._ten_readings_display.hide()  # type: ignore

        self._information_display.show()

    def handle_temperature_alarm(self):
        """
        Handles text input for the temperature alarm field
        """
        if self._temperature_alarm_field.hasAcceptableInput():
            temperature_alarm_value = float(self._temperature_alarm_field.text())
            if temperature_alarm_value < self._sensor_readings.max_temperature():
                self._temperature_alarm_output.setText("A temperature reading has tripped the alarm")
            else:
                self._temperature_alarm_output.setText("All is right in the world!")
        elif len(self._temperature_alarm_field.text()) == 0:
            self._temperature_alarm_output.setText("All is right in the world!")
        else:
            self._temperature_alarm_output.setText("An invalid temperature value has been entered")

    def handle_humidity_alarm(self):
        """
        Handles text input for the humidity alarm field
        """
        if self._humidity_alarm_field.hasAcceptableInput():
            humidity_alarm_value = float(self._humidity_alarm_field.text())
            if humidity_alarm_value < self._sensor_readings.max_humidity():
                self._humidity_alarm_output.setText("A humidity reading has tripped the alarm")
            else:
                self._humidity_alarm_output.setText("All is right in the world!")
        elif len(self._humidity_alarm_field.text()) == 0:
            self._humidity_alarm_output.setText("All is right in the world!")
        else:
            self._humidity_alarm_output.setText("An invalid humidity value has been entered")

    def handle_current_mode(self):
        """
        Determines the current mode and delegates operation to the associated handler function.
        also handles logic not tied to a specific mode
        """
        self.handle_temperature_alarm()
        self.handle_humidity_alarm()
        match self._display_state.display_mode:
            case DisplayMode.NONE:
                self.handle_mode_none()
            case DisplayMode.READ_SINGLE:
                self.handle_mode_single_reading()
            case DisplayMode.READ_TEN:
                self.handle_mode_ten_readings()
            case DisplayMode.DISPLAY_AVERAGE:
                self.handle_mode_calculations()
            case _:
                print("Not Implemented")
