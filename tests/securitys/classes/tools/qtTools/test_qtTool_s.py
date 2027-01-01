"""extra import"""
import subprocess
import sys
import unittest

"""core imports"""
from tests.commons.testHelpers.testGraphics import *
from tests.commons.commonToolTests_s import *

@unittest.skipIf(QT_IS_INSTALLED == False, QT_MISSING_TEXT)
class Test_qtTool_s(GraphicTests, CommonToolTests_s, unittest.TestCase):
    """
        security testing class of the QtTool

            heritage:
                GraphicTests
                CommonToolTests_s

            test scenarios (in addition to the inherited scenarios):
                1. Never an exception with bad values
                2. A drawing with an error never stops the window
                3. Without screen, the program continues
                4. The html of a text is never interpreted
    """

    coreClass = QtTool

    def setUp(self):
        GraphicTests.setUp(self)
        self.lockedTool = QtTool(id=1, toolConfig={"safeMode": True}, readOnly=True)

    def test_security_bad_values_never_raise(self):
        def draw(painter, width, height):
            area = (0, 0, 10, 10)

            for badValue in (None, "", "bad", -5, True, b"ab", [], {}, [[]], (None,) * 4, float("nan"), float("inf"), 10 ** 400, "\0", "\udce9"):
                assert QtTool.draw_rectangle(painter, badValue, "#ffffff") == False
                assert QtTool.draw_rectangle(painter, area, badValue) == False
                assert QtTool.draw_rectangle(painter, area, "#ffffff", radius=badValue) == False
                assert QtTool.draw_shadow(painter, area, size=badValue) == False
                assert QtTool.draw_light(painter, area, "#ffffff", opacity=badValue) == False
                assert QtTool.draw_text(painter, area, "a", "#ffffff", size=badValue) == False
                assert QtTool.draw_line(painter, badValue, "#ffffff") == False
                assert QtTool.draw_polygon(painter, badValue, "#ffffff") == False
                assert QtTool.draw_circle(painter, badValue, 5, "#ffffff") == False
                assert QtTool.draw_arc(painter, area, "#ffffff", percentage=badValue) == False
                assert QtTool.draw_picture(painter, area, badValue) == False
                assert QtTool.create_picture(badValue, badValue, print) is None
                assert QtTool.load_picture(badValue) is None
                assert QtTool.show_widget(badValue) == False
                assert QtTool.listen_touch(badValue, print) == False
                assert QtTool.start_timer(badValue, badValue) is None
                assert QtTool.get_text_size("a", badValue) == (0, 0)
                assert QtTool.get_font_family([badValue]) == ""

        self.draw_in_picture(draw)
        assert self.receivedErrors == []

    def test_security_drawing_with_an_error(self):
        def draw(painter, width, height):
            painter.save()
            raise RuntimeError("bad drawing")

        window = QtTool.create_window("bad", 100, 100, drawMethod=draw, closeMethod=lambda: 1 / 0)
        QtTool.show_widget(window)
        assert self.wait_for(lambda: len(self.receivedErrors) > 0) == True
        assert window.isVisible() == True

        # the window accepts a correct drawing after the error, and an error never blocks its end
        window.drawMethod = lambda painter, width, height: QtTool.draw_rectangle(painter, (0, 0, width, height), "#00ff00")
        assert window.grab().toImage().pixelColor(50, 50).name() == "#00ff00"
        assert QtTool.close_widget(window) == True
        assert isinstance(self.receivedErrors[-1], ZeroDivisionError)

    @unittest.skipIf(sys.platform in ("win32", "darwin"), "these systems always have a screen")
    def test_security_without_screen(self):
        # another program: without the check of the tool, Qt would stop it immediately
        code = "from classes.tools.qtTools.qtTool import QtTool; print(QtTool.create_application(), QtTool.create_window('a'), QtTool.run_application())"
        environment = {name: value for name, value in os.environ.items() if name not in ("DISPLAY", "WAYLAND_DISPLAY", "QT_QPA_PLATFORM")}
        result = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, env=environment, timeout=60)
        assert (result.returncode, result.stdout.strip()) == (0, "False None 1")

    def test_security_html_is_not_interpreted(self):
        def draw(text):
            return self.draw_in_picture(lambda painter, width, height: QtTool.draw_text(painter, (0, 0, width, height), text, "#ffffff", size=20), 400, 40)

        assert draw("<b>a</b>") != draw("a")
