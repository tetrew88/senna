"""
    tools shared by the tests of the graphic classes: the windows are created in memory, nothing appears on the screen
"""

"""extra import"""
import os
import shutil
import sys
import tempfile
import time

# chosen before the creation of the application: Qt draws in memory, on all the systems
os.environ["QT_QPA_PLATFORM"] = "offscreen"

# windows: without screen, Qt does not find the fonts by itself (see WebTool.get_window_environment)
if sys.platform == "win32":
    os.environ.setdefault("QT_QPA_FONTDIR", os.path.join(os.environ.get("WINDIR", "C:\\Windows"), "Fonts"))

"""core imports"""
from classes.tools.qtTools.qtTool import *

if QT_IS_INSTALLED:
    from PySide6.QtCore import QPoint
    from PySide6.QtTest import QTest

QT_MISSING_TEXT = "Qt (PySide6-Essentials) is not installed on this computer"

class GraphicTests:
    """
        mother of the tests which use a window

            attributes:
                directory: temporary folder, deleted after each test
                receivedErrors: errors given by the tool to its errorMethod
                gestures: gestures received by keep_gesture (list of (name, point))
    """
    def setUp(self):
        assert QtTool.create_application("senna tests") == True
        # a stop asked by the previous test, and not yet received, would close the window of this one
        QtTool.refresh_application()
        self.directory = tempfile.mkdtemp()
        self.receivedErrors = []
        self.gestures = []
        QtTool.set_error_method(self.receivedErrors.append)

    def tearDown(self):
        QtTool.set_error_method(None)
        shutil.rmtree(self.directory, ignore_errors=True)

    def keep_gesture(self, gesture: str, point: tuple):
        self.gestures.append((gesture, point))

    def get_gestures_names(self):
        return [name for name, point in self.gestures]

    def wait_for(self, condition, timeout: float = 5):
        """
            method used for let the windows work until a condition is true

                return:
                    bool (False if the condition is still false after the timeout)
        """
        endTime = time.monotonic() + timeout

        while condition() == False and time.monotonic() < endTime:
            QtTool.refresh_application()
            time.sleep(0.005)

        return condition()

    def draw_in_picture(self, drawMethod, width: int = 100, height: int = 100):
        """
            method used for draw in memory and read the result

                return:
                    QImage (pixelColor(x, y).name() gives the color of a point)
        """
        picture = QtTool.create_picture(width, height, drawMethod)
        assert picture is not None

        return picture.toImage()
