import matplotlib  # NOQA
matplotlib.use("Qt5Agg")  # NOQA

from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg  # type: ignore NOQA
from matplotlib.figure import Figure  # NOQA


class MplCanvas(FigureCanvasQTAgg):
    """
    Simple wrapper around a matplotlib figure canvas with an embedded figure
    """

    def __init__(self):
        """
        Initializes the canvas with a subplot
        """
        figure = Figure()
        self.axes = figure.add_subplot()  # type: ignore

        super().__init__(figure)
