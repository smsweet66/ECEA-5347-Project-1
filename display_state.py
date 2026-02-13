from enum import Enum


class DisplayMode(Enum):
    """
    Enum that described the current displayed information on the main page
    """
    NONE = 0
    READ_SINGLE = 1
    READ_TEN = 2
    DISPLAY_AVERAGE = 3


class DisplayState:
    """
    Stores information about the current display mode
     - `display_mode`: The current display mode
     - `in_progress`: Whether the display mode is currently being acted upon
    """
    display_mode = DisplayMode.NONE
    in_progress = False
