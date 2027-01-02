"""extra import"""
import importlib.util
import os
import sys
import threading
import unittest
import warnings
from unittest import mock

"""core imports"""
from globalValues import TOUCH_TAP
from tests.commons.testHelpers.testGraphics import *
from tests.commons.commonClassTests_u import *

if QT_IS_INSTALLED:
    from PySide6.QtCore import QEvent, QPointF, Qt
    from PySide6.QtGui import QMouseEvent
    from PySide6.QtWidgets import QApplication

@unittest.skipIf(QT_IS_INSTALLED == False, QT_MISSING_TEXT)
class Test_qtTool_u(GraphicTests, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the QtTool

            heritage:
                GraphicTests
                CommonClassTests_u

            test list (in addition to the inherited tests):
                class conformity
                creation
                check methods
                is methods
                get methods
                error methods
                create_application
                run_application and stop_application
                call_in_window
                timers
                widgets
                windows
                resizeMethod
                text fields
                scroll area
                touch ended by a scroll
                draw_border
                get_pixel_ratio
                enable_widget and delete_widget
                deleted widget
                save_widget_picture
                touch gestures
                touch cancelled
                touch scroll
                draw_rectangle
                draw_shadow and draw_light
                draw_text
                draw_line and draw_circle
                draw_polygon
                draw_color_wheel
                draw_arc
                keep touch
                pictures
                other threads
                Qt not installed
                draw_window_changes
                pictures of a distant window
                give_touch
                distant text fields
    """

    coreClass = QtTool

    def setUp(self):
        GraphicTests.setUp(self)
        self.instance = QtTool(id=1, toolId=10, toolConfig={"timeout": 5}, readOnly=False, description="testDescription", tags=["testTag"], priority=2)

    def test_class_conformity(self):
        assert isinstance(self.instance, Tool)
        assert (self.instance.classType, self.instance.className, self.instance.toolType, self.instance.toolName) == ("QtTool", "QtTool", "qtTool", "QtTool")
        assert self.instance.isConform == True

    def test_creation(self):
        tool = QtTool()
        assert tool.readOnly == True
        assert (tool.toolVersion, tool.description) == ("1.0.0", "instance of qt tool")

        with self.assertRaises(TypeError):
            QtTool(toolName=1)

    def test_check_methods(self):
        for value, isConform in [(1, True), (-2.5, True), (True, False), ("1", False), (float("nan"), False), (float("inf"), False), (MAX_GRAPHIC_SIZE + 1, False)]:
            assert QtTool.check_number_conformity(value) == isConform, value
        for value, isConform in [("#ff8a3d", True), ("#FF8A3D", True), ("ff8a3d", False), ("#ff8a3", False), ("#ff8a3g", False), ("red", False), ("#ff8a3d\n", False), (None, False)]:
            assert QtTool.check_color_conformity(value) == isConform, value
        for value, isConform in [(0, True), (100, True), (-1, False), (101, False), ("50", False)]:
            assert QtTool.check_opacity_conformity(value) == isConform, value
        for value, isConform in [((0, 0, 0, 0), True), ([-5, 2.5, 10, 10], True), ((0, 0, -1, 5), False), ((0, 0, 5, -1), False), ((0, 0, 5), False), ((0, 0, "5", 5), False), (None, False)]:
            assert QtTool.check_area_conformity(value) == isConform, value
        for value, isConform in [(1, True), (0, False), (-1, False), (None, False)]:
            assert QtTool.check_size_conformity(value) == isConform, value

        assert QtTool.check_widget_conformity(QtTool.create_widget()) == True
        assert QtTool.check_widget_conformity("widget") == False
        assert QtTool.check_painter_conformity(QPainter()) == False
        assert QtTool.check_painter_conformity(None) == False

    def test_is_methods(self):
        assert QtTool.is_qt_installed() == True
        assert QtTool.is_application_created() == True
        assert QtTool.is_window_thread() == True
        assert QtTool.is_touch_screen_available() in (True, False)

        with mock.patch.object(sys, "platform", "win32"), mock.patch.dict(os.environ, {}, clear=True):
            assert QtTool.is_screen_available() == True
        with mock.patch.object(sys, "platform", "linux"):
            with mock.patch.dict(os.environ, {}, clear=True):
                assert QtTool.is_screen_available() == False
            for name in ("DISPLAY", "WAYLAND_DISPLAY", "QT_QPA_PLATFORM"):
                with mock.patch.dict(os.environ, {name: "value"}, clear=True):
                    assert QtTool.is_screen_available() == True

    def test_get_methods(self):
        assert QtTool.get_qt_version().startswith("6.")
        assert min(QtTool.get_screen_size()) > 0
        assert QtTool.get_widget_size(None) == (0, 0)

        with mock.patch.object(QFontDatabase, "families", return_value=["First", "Second"]) as families, mock.patch.object(QtTool, "foundFamilies", {}):
            assert QtTool.get_font_family(["Unknown", "Second", "First"]) == "Second"
            assert QtTool.get_font_family(["Unknown", "Second", "First"]) == "Second"
            # searched only one time
            assert families.call_count == 1
            assert QtTool.get_font_family(["Unknown"]) == ""
            assert QtTool.get_font(12, ["Second"]).family() == "Second"
        assert QtTool.get_font_family(None) == ""

        font = QtTool.get_font(0.2, isBold=True)
        assert (font.pixelSize(), font.bold()) == (1, True)
        for values in ((0,), ("12",), (12, None, "yes")):
            assert QtTool.get_font(*values) is None

        assert QtTool.get_text_size("a text", 20)[1] > QtTool.get_text_size("a text", 10)[1] > 0
        assert QtTool.get_text_size("a text", 0) == (0, 0)
        assert QtTool.get_text_size(None, 10) == (0, 0)

        assert QtTool.get_color("#ff8a3d").name() == "#ff8a3d"
        assert round(QtTool.get_color("#ff8a3d", 50).alphaF(), 1) == 0.5
        assert QtTool.get_color("orange") is None
        assert QtTool.get_color("#ff8a3d", 200) is None

    def test_error_methods(self):
        def fail(*values):
            raise ValueError("bad method")

        assert QtTool.execute_method(None) == True
        assert QtTool.execute_method(self.keep_gesture, "tap", (1, 2)) == True
        assert self.gestures == [("tap", (1, 2))]
        assert QtTool.execute_method(fail, 1) == False
        assert [str(error) for error in self.receivedErrors] == ["bad method"]

        assert QtTool.set_error_method("method") == False

        with mock.patch("traceback.print_exception") as terminal:
            assert QtTool.set_error_method(None) == True
            assert QtTool.execute_method(fail) == False
            assert terminal.call_count == 1

        with mock.patch("traceback.print_exc") as terminal:
            QtTool.set_error_method(fail)
            assert QtTool.execute_method(fail) == False
            assert terminal.call_count == 1

    def test_create_application(self):
        application = QApplication.instance()
        assert QtTool.create_application("other") == True
        assert QApplication.instance() is application

        # the application is only simulated: Qt accepts only one by program
        with mock.patch.object(QtTool, "is_application_created", return_value=False), mock.patch("classes.tools.qtTools.qtTool.QApplication") as simulatedApplication:
            savedCaller = QtTool.caller
            assert QtTool.create_application("my program") == True
            QtTool.caller = savedCaller
            simulatedApplication.assert_called_once_with(["my program"])
            simulatedApplication.return_value.setApplicationName.assert_called_once_with("my program")

            assert QtTool.create_application(1) == False
            with mock.patch.object(QtTool, "is_screen_available", return_value=False):
                assert QtTool.create_application() == False
            with mock.patch("threading.current_thread"):
                assert QtTool.create_application() == False

            assert QtTool.run_application() == GRAPHIC_FAILURE_CODE
            assert QtTool.stop_application() == False
            assert QtTool.refresh_application() == False
            assert QtTool.call_in_window(print) == False
            assert QtTool.get_screen_size() == (0, 0)
            assert QtTool.is_touch_screen_available() == False

    def test_run_and_stop_application(self):
        timer = QtTool.start_timer(lambda: QtTool.stop_application(3), 0.01, isRepeated=False)
        assert timer is not None
        assert QtTool.run_application() == 3
        assert QtTool.stop_application("3") == False

    def test_call_in_window(self):
        assert QtTool.call_in_window(self.keep_gesture, "tap", (1, 2)) == True
        # queued: nothing is done before the windows work
        assert self.gestures == []
        assert self.wait_for(lambda: self.gestures == [("tap", (1, 2))]) == True
        assert QtTool.call_in_window("method") == False

    def test_timers(self):
        calls = []
        timer = QtTool.start_timer(lambda: calls.append(1), 0.005)
        assert self.wait_for(lambda: len(calls) >= 3) == True
        assert QtTool.stop_timer(timer) == True
        assert timer.isActive() == False

        singleTimer = QtTool.start_timer(lambda: calls.clear(), 0, isRepeated=False)
        assert self.wait_for(lambda: calls == []) == True
        assert singleTimer.isActive() == False

        for values in ((None, 1), (print, -1), (print, "1"), (print, 1, "yes")):
            assert QtTool.start_timer(*values) is None
        assert QtTool.stop_timer("timer") == False

    def test_animations(self):
        values = []
        ends = []
        animation = QtTool.start_animation(values.append, 0, 1, 0.05, lambda: ends.append(1))
        assert self.wait_for(lambda: ends == [1]) == True
        assert (values[-1], values == sorted(values), animation is not None) == (1, True, True)

        # stopped: its end is not called
        animation = QtTool.start_animation(values.append, 0, 1, 5, lambda: ends.append(2))
        values.clear()
        assert (QtTool.stop_animation(animation), values, ends) == (True, [], [1])

        for badValues in ((None, 0, 1, 1), (print, "0", 1, 1), (print, 0, None, 1), (print, 0, 1, -1), (print, 0, 1, 1, "end")):
            assert QtTool.start_animation(*badValues) is None
        assert QtTool.stop_animation("animation") == False

    def test_widgets(self):
        drawings = []
        widget = QtTool.create_widget(drawMethod=lambda painter, width, height: drawings.append((width, height)))
        assert QtTool.place_widget(widget, (5, 6, 120.4, 80)) == True
        assert QtTool.get_widget_size(widget) == (120, 80)
        assert QtTool.get_widget_area(widget) == (5, 6, 120, 80)
        assert QtTool.get_widget_area(None) == (0, 0, 0, 0)
        assert QtTool.show_widget(widget) == True
        assert self.wait_for(lambda: (120, 80) in drawings) == True

        drawings.clear()
        assert QtTool.redraw_widget(widget) == True
        assert self.wait_for(lambda: len(drawings) == 1) == True
        assert QtTool.hide_widget(widget) == True
        assert widget.isVisible() == False

        child = QtTool.create_widget(widget)
        assert child.parent() is widget
        assert QtTool.show_widget(child) == True

        assert QtTool.create_widget("parent") is None
        assert QtTool.create_widget(drawMethod="draw") is None
        assert QtTool.create_widget(closeMethod=1) is None
        assert QtTool.place_widget(widget, (1, 2)) == False
        assert QtTool.show_widget(widget, isFullScreen=1) == False
        for method in (QtTool.show_widget, QtTool.hide_widget, QtTool.close_widget, QtTool.redraw_widget, QtTool.stop_listen_touch, QtTool.enable_touch_scroll):
            assert method(None) == False

    def test_windows(self):
        closed = []
        window = QtTool.create_window("my window", 300, 200, closeMethod=lambda: closed.append(True))
        assert (window.windowTitle(), QtTool.get_widget_size(window)) == ("my window", (300, 200))
        assert QtTool.show_widget(window, isFullScreen=True) == True
        assert window.isFullScreen() == True

        # in its frame again, with its first size
        assert QtTool.show_widget(window, isFullScreen=False) == True
        assert (window.isFullScreen(), window.isVisible()) == (False, True)
        assert self.wait_for(lambda: QtTool.get_widget_size(window) == (300, 200)) == True

        assert QtTool.close_widget(window) == True
        assert closed == [True]

        # never bigger than the screen
        assert QtTool.get_widget_size(QtTool.create_window("big", 100000, 100000)) == QtTool.get_screen_size()

        for values in ((1,), ("window", 0), ("window", 10, "10"), ("window", 10, 10, "draw")):
            assert QtTool.create_window(*values) is None

    def test_resize_method(self):
        sizes = []
        window = QtTool.create_window("window", 100, 100, resizeMethod=lambda width, height: sizes.append((width, height)))
        QtTool.show_widget(window)
        QtTool.place_widget(window, (0, 0, 150, 120))
        assert self.wait_for(lambda: (150, 120) in sizes) == True

    def test_text_fields(self):
        texts = []
        parent = QtTool.create_window("window", 200, 100)
        field = QtTool.create_text_field(parent, "a", "write here", maxLength=3, changeMethod=texts.append)
        assert (field.text(), field.placeholderText(), field.echoMode()) == ("a", "write here", QLineEdit.EchoMode.Normal)
        QTest.keyClicks(field, "bcd")
        assert texts == ["ab", "abc"]

        # a change made by the program is not given
        assert QtTool.set_text_field_text(field, "x") == QtTool.set_text_field_text(field, "x") == True
        assert (field.text(), texts) == ("x", ["ab", "abc"])
        assert QtTool.set_text_field_text(field, 1) == False
        assert QtTool.set_text_field_text(parent, "x") == False

        assert QtTool.create_text_field(parent, isHidden=True).echoMode() == QLineEdit.EchoMode.Password
        for values in ({"text": 1}, {"placeholder": None}, {"isHidden": 1}, {"maxLength": 0}, {"maxLength": GRAPHIC_TEXT_MAX_LENGTH + 1}, {"changeMethod": "method"}):
            assert QtTool.create_text_field(parent, **values) is None, values
        assert QtTool.create_text_field(None) is None

        assert QtTool.set_text_field_style(field, "#ffffff", "#ff8a3d", 20) == True
        assert "#ff8a3d" in field.styleSheet()
        for values in ((parent, "#ffffff", "#ff8a3d"), (field, "white; border: 1px", "#ff8a3d"), (field, "#ffffff", None), (field, "#ffffff", "#ff8a3d", 0)):
            assert QtTool.set_text_field_style(*values) == False

    def test_deleted_widget(self):
        parent = QtTool.create_widget()
        child = QtTool.create_widget(parent)
        parent.deleteLater()
        QApplication.sendPostedEvents(parent, 52)
        assert QtTool.check_widget_conformity(child) == False
        assert QtTool.redraw_widget(child) == False
        assert QtTool.get_widget_size(child) == (0, 0)

    def test_window_in_front(self):
        window = QtTool.create_window("front", 300, 200)
        assert QtTool.show_window_in_front(window) == True
        assert window.isVisible() == True
        window.showMinimized()
        assert QtTool.show_window_in_front(window) == True
        assert (window.isVisible(), window.isMinimized()) == (True, False)

        # a Raspberry with wayland: the window appears again
        with mock.patch.object(QApplication, "platformName", return_value="wayland"), mock.patch.object(window, "hide", wraps=window.hide) as hide:
            assert QtTool.show_window_in_front(window) == True
            assert (hide.call_count, window.isVisible()) == (1, True)

        assert QtTool.show_window_in_front(None) == False

    def test_allow_other_windows(self):
        windll = mock.Mock()
        windll.user32.AllowSetForegroundWindow.side_effect = [1, 0]

        with mock.patch("classes.tools.qtTools.qtTool.sys.platform", "win32"), mock.patch("classes.tools.qtTools.qtTool.ctypes.windll", windll, create=True):
            assert (QtTool.allow_other_windows(), QtTool.allow_other_windows()) == (True, False)

        with mock.patch("classes.tools.qtTools.qtTool.sys.platform", "linux"):
            assert QtTool.allow_other_windows() == True

    def test_window_picture(self):
        window = QtTool.create_window("picture", 300, 200, drawMethod=lambda painter, width, height: QtTool.draw_rectangle(painter, (0, 0, width, height), "#ff0000"))
        QtTool.show_widget(window)

        for size, result in [((150, 150), (150, 100)), ((600, 600), (300, 200))]:
            picture = QtTool.read_picture(QtTool.create_window_picture(window, *size))
            assert picture.size().toTuple() == result
            assert picture.toImage().pixelColor(10, 10).red() > 250

        assert (QtTool.create_window_picture(None, 10, 10), QtTool.create_window_picture(window, 0, 10), QtTool.create_window_picture(window, 10, "10")) == (b"", b"", b"")
        assert (QtTool.read_picture(b"text"), QtTool.read_picture("text")) == (None, None)

    def test_save_widget_picture(self):
        widget = QtTool.create_widget(drawMethod=lambda painter, width, height: QtTool.draw_rectangle(painter, (0, 0, width, height), "#ff8a3d"))
        QtTool.place_widget(widget, (0, 0, 50, 40))
        path = os.path.join(self.directory, "widget.png")
        assert QtTool.save_widget_picture(widget, path) == True
        picture = QtTool.load_picture(path).toImage()
        assert (picture.width(), picture.height(), picture.pixelColor(25, 20).name()) == (50, 40, "#ff8a3d")
        assert QtTool.save_widget_picture(widget, os.path.join(self.directory, "unknown", "widget.png")) == False
        assert QtTool.save_widget_picture(widget, None) == False

    def create_listened_widget(self):
        widget = QtTool.create_widget()
        QtTool.place_widget(widget, (0, 0, 300, 200))
        QtTool.show_widget(widget)
        assert QtTool.listen_touch(widget, self.keep_gesture) == True

        return widget

    def test_touch_gestures(self):
        widget = self.create_listened_widget()
        leftButton = Qt.MouseButton.LeftButton

        QTest.mouseClick(widget, leftButton, pos=QPointF(10, 20).toPoint())
        assert self.gestures == [("press", (10, 20)), ("tap", (10, 20)), ("release", (10, 20))]

        # second press of a double click
        self.gestures.clear()
        QTest.mouseDClick(widget, leftButton)
        QTest.mouseRelease(widget, leftButton)
        assert self.get_gestures_names()[-3:] == ["press", "tap", "release"]

        # quick movement
        self.gestures.clear()
        QTest.mousePress(widget, leftButton, pos=QPointF(10, 20).toPoint())
        QTest.mouseMove(widget, QPointF(12, 20).toPoint())
        QTest.mouseMove(widget, QPointF(150, 20).toPoint())
        QTest.mouseRelease(widget, leftButton, pos=QPointF(150, 20).toPoint())
        assert self.get_gestures_names() == ["press", "drag", "swipeRight", "release"]

        # the finger comes back to its start: nothing is recognized
        self.gestures.clear()
        QTest.mousePress(widget, leftButton, pos=QPointF(10, 20).toPoint())
        QTest.mouseMove(widget, QPointF(150, 20).toPoint())
        QTest.mouseMove(widget, QPointF(10, 20).toPoint())
        QTest.mouseRelease(widget, leftButton, pos=QPointF(10, 20).toPoint())
        assert self.get_gestures_names() == ["press", "drag", "drag", "release"]

        # long press: given before the finger leaves, then no tap
        self.gestures.clear()
        QTest.mousePress(widget, leftButton, pos=QPointF(10, 20).toPoint())
        assert self.wait_for(lambda: len(self.gestures) == 2) == True
        QTest.mouseRelease(widget, leftButton, pos=QPointF(10, 20).toPoint())
        assert self.get_gestures_names() == ["press", "longPress", "release"]

        # the other buttons and the movements without press are ignored
        self.gestures.clear()
        QTest.mouseClick(widget, Qt.MouseButton.RightButton)
        QTest.mouseMove(widget, QPointF(30, 30).toPoint())
        assert self.gestures == []

    def test_touch_cancelled(self):
        widget = self.create_listened_widget()
        assert QtTool.listen_touch(widget, "method") == False

        # the new method replaces the old one
        otherGestures = []
        assert QtTool.listen_touch(widget, lambda gesture, point: otherGestures.append(gesture)) == True
        QTest.mouseClick(widget, Qt.MouseButton.LeftButton)
        assert (self.gestures, otherGestures) == ([], ["press", "tap", "release"])

        # the widget disappears under the finger
        otherGestures.clear()
        QTest.mousePress(widget, Qt.MouseButton.LeftButton)
        listener = widget.sennaTouchListener
        QtTool.hide_widget(widget)
        assert listener.startPoint is None
        listener.end_long_press_wait()
        assert otherGestures == ["press"]

        assert QtTool.stop_listen_touch(widget) == True
        assert QtTool.stop_listen_touch(widget) == False
        QTest.mouseClick(widget, Qt.MouseButton.LeftButton)
        assert otherGestures == ["press"]

    def test_keep_touch(self):
        window = QtTool.create_window("test", 400, 300)
        widget = QtTool.create_widget(window)
        QtTool.place_widget(widget, (10, 20, 100, 50))
        assert QtTool.get_kept_areas(window) == []
        assert QtTool.keep_touch(widget) == True
        QtTool.show_widget(window)
        QtTool.show_widget(widget)
        assert QtTool.is_widget_visible(widget) == True
        assert QtTool.get_kept_areas(window) == [[10, 20, 100, 50]]
        QtTool.hide_widget(widget)
        assert QtTool.is_widget_visible(widget) == False
        assert QtTool.get_kept_areas(window) == []
        assert QtTool.stop_touch_scroll(widget) == True
        QtTool.close_widget(window)

        for badWidget in [None, "widget"]:
            assert (QtTool.keep_touch(badWidget), QtTool.stop_touch_scroll(badWidget), QtTool.is_widget_visible(badWidget), QtTool.get_kept_areas(badWidget)) == (False, False, False, [])

    def test_touch_scroll(self):
        widget = QtTool.create_widget()
        assert QtTool.enable_touch_scroll(widget) == True
        assert QScroller.hasScroller(widget) == True

    def test_draw_rectangle(self):
        image = self.draw_in_picture(lambda painter, width, height: QtTool.draw_rectangle(painter, (10, 10, 80, 80), "#ff0000", radius=20))
        assert image.pixelColor(50, 50).name() == "#ff0000"
        # outside, then in the rounded corner
        assert image.pixelColor(5, 5).alpha() == image.pixelColor(11, 11).alpha() == 0

        image = self.draw_in_picture(lambda painter, width, height: QtTool.draw_rectangle(painter, (0, 0, 100, 100), "#000000", secondColor="#ffffff", borderColor="#00ff00", borderWidth=4))
        assert image.pixelColor(50, 20).red() < image.pixelColor(50, 80).red()
        assert image.pixelColor(1, 50).name() == "#00ff00"

        image = self.draw_in_picture(lambda painter, width, height: QtTool.draw_rectangle(painter, (0, 0, 100, 100), "#ff0000", opacity=50))
        assert 126 <= image.pixelColor(50, 50).alpha() <= 129

        def draw_bad(painter, width, height):
            area = (0, 0, 10, 10)
            assert QtTool.draw_rectangle(None, area, "#ff0000") == False
            assert QtTool.draw_rectangle(painter, None, "#ff0000") == False
            for values in ({"color": "red"}, {"secondColor": "red"}, {"borderColor": "red"}, {"radius": -1}, {"opacity": 101}, {"borderWidth": 0}):
                assert QtTool.draw_rectangle(painter, area, **{"color": "#ff0000", **values}) == False, values

        self.draw_in_picture(draw_bad)

    def test_draw_shadow_and_light(self):
        image = self.draw_in_picture(lambda painter, width, height: QtTool.draw_shadow(painter, (20, 20, 60, 60), radius=5, size=20))
        assert image.pixelColor(50, 50).alpha() > image.pixelColor(50, 90).alpha() > 0
        assert image.pixelColor(1, 1).alpha() == 0

        image = self.draw_in_picture(lambda painter, width, height: QtTool.draw_light(painter, (0, 0, width, height), "#ff8a3d", opacity=80))
        assert image.pixelColor(50, 50).alpha() > image.pixelColor(75, 50).alpha() > image.pixelColor(98, 50).alpha()

        def draw_bad(painter, width, height):
            assert QtTool.draw_shadow(painter, (0, 0, 10, 10), size=0) == False
            assert QtTool.draw_shadow(painter, (0, 0, 10, 10), radius=-1) == False
            assert QtTool.draw_light(painter, (0, 0, 10, 10), "red") == False
            assert QtTool.draw_light(painter, (0, 0, 10), "#ff0000") == False

        self.draw_in_picture(draw_bad)

    def test_draw_text(self):
        def get_columns(image):
            # columns of the picture which contain a part of the text
            return [x for x in range(image.width()) if any(image.pixelColor(x, y).alpha() > 0 for y in range(image.height()))]

        columns = {}

        for alignment in GRAPHIC_ALIGNMENTS:
            image = self.draw_in_picture(lambda painter, width, height: QtTool.draw_text(painter, (0, 0, width, height), "ab", "#ffffff", size=20, alignment=alignment), 200, 40)
            columns[alignment] = get_columns(image)

        assert columns["left"][0] < 10 and columns["left"][-1] < 100
        assert columns["center"][0] > 70 and columns["center"][-1] < 130
        assert columns["right"][0] > 100 and columns["right"][-1] > 190

        # a too long text stays in its area
        image = self.draw_in_picture(lambda painter, width, height: QtTool.draw_text(painter, (0, 0, 80, height), "a very long text\non two lines", "#ffffff", size=20), 200, 40)
        assert get_columns(image)[-1] < 82

        def draw_bad(painter, width, height):
            area = (0, 0, 10, 10)
            assert QtTool.draw_text(painter, area, 1, "#ffffff") == False
            assert QtTool.draw_text(painter, area, "a", "white") == False
            assert QtTool.draw_text(painter, area, "a", "#ffffff", size=0) == False
            assert QtTool.draw_text(painter, area, "a", "#ffffff", alignment="top") == False
            assert QtTool.draw_text(painter, None, "a", "#ffffff") == False

        self.draw_in_picture(draw_bad)

    def test_draw_line_and_circle(self):
        image = self.draw_in_picture(lambda painter, width, height: QtTool.draw_line(painter, [(10, 50), (90, 50), (90, 90)], "#00ff00", width=6))
        assert image.pixelColor(50, 50).name() == image.pixelColor(90, 70).name() == "#00ff00"
        assert image.pixelColor(50, 70).alpha() == 0

        image = self.draw_in_picture(lambda painter, width, height: QtTool.draw_circle(painter, (50, 50), 20, "#0000ff"))
        assert image.pixelColor(50, 50).name() == "#0000ff"
        assert image.pixelColor(50, 75).alpha() == 0

        def draw_bad(painter, width, height):
            for points in ([(0, 0)], None, [(0, 0), "b"], "ab"):
                assert QtTool.draw_line(painter, points, "#00ff00") == False
            assert QtTool.draw_line(painter, [(0, 0), (1, 1)], "#00ff00", width=0) == False
            assert QtTool.draw_line(painter, [(0, 0), (1, 1)], "green") == False
            assert QtTool.draw_circle(painter, (0, 0), 0, "#0000ff") == False
            assert QtTool.draw_circle(painter, None, 5, "#0000ff") == False
            assert QtTool.draw_circle(painter, (0, 0), 5, "blue") == False

        self.draw_in_picture(draw_bad)

    def test_draw_polygon(self):
        image = self.draw_in_picture(lambda painter, width, height: QtTool.draw_polygon(painter, [(0, 0), (100, 0), (0, 100)], "#00ff00"))
        assert image.pixelColor(20, 20).name() == "#00ff00"
        assert image.pixelColor(80, 80).alpha() == 0

        def draw_bad(painter, width, height):
            for points in ([(0, 0), (1, 1)], None, [(0, 0), (1, 1), "b"], "abc"):
                assert QtTool.draw_polygon(painter, points, "#00ff00") == False
            assert QtTool.draw_polygon(painter, [(0, 0), (1, 1), (0, 1)], "green") == False

        self.draw_in_picture(draw_bad)
        assert QtTool.draw_polygon(None, [(0, 0), (1, 1), (0, 1)], "#00ff00") == False

    def test_draw_color_wheel(self):
        image = self.draw_in_picture(lambda painter, width, height: QtTool.draw_color_wheel(painter, (50, 50), 50))
        assert image.pixelColor(50, 50).lightness() > 245
        assert image.pixelColor(0, 0).alpha() == 0
        top, bottom = image.pixelColor(50, 2), image.pixelColor(50, 97)
        assert top.green() > 240 and top.blue() < 30
        assert bottom.blue() > 240 and bottom.green() < 30

        def draw_bad(painter, width, height):
            assert QtTool.draw_color_wheel(painter, None, 50) == False
            assert QtTool.draw_color_wheel(painter, (50, 50), 0) == False
            assert QtTool.draw_color_wheel(None, (50, 50), 50) == False

        self.draw_in_picture(draw_bad)

    def test_draw_arc(self):
        def draw_gauge(percentage, **values):
            return self.draw_in_picture(lambda painter, width, height: QtTool.draw_arc(painter, (0, 0, width, height), "#ff8a3d", percentage, **values))

        # half of the gauge: the left is drawn, not the right, and the bottom is open
        image = draw_gauge(50)
        assert image.pixelColor(5, 50).name() == "#ff8a3d"
        assert image.pixelColor(94, 50).alpha() == image.pixelColor(50, 94).alpha() == 0
        assert draw_gauge(100).pixelColor(94, 50).name() == "#ff8a3d"
        assert draw_gauge(100, angle=360).pixelColor(50, 94).name() == "#ff8a3d"

        image = draw_gauge(0)
        assert all(image.pixelColor(x, y).alpha() == 0 for x in range(100) for y in range(100))

        def draw_bad(painter, width, height):
            area = (0, 0, 10, 10)
            for values in ({"percentage": 101}, {"percentage": "5"}, {"width": 0}, {"angle": 361}, {"angle": 0}, {"color": "red"}, {"area": None}):
                assert QtTool.draw_arc(painter, **{"area": area, "color": "#ff8a3d", **values}) == False, values

        self.draw_in_picture(draw_bad)

    def test_pictures(self):
        picture = QtTool.create_picture(20, 10, lambda painter, width, height: QtTool.draw_rectangle(painter, (0, 0, width, height), "#ff0000"), pixelRatio=2)
        assert (picture.width(), picture.height(), picture.devicePixelRatio()) == (40, 20, 2)

        # stretched to the size of the area
        image = self.draw_in_picture(lambda painter, width, height: QtTool.draw_picture(painter, (0, 0, width, height), picture))
        assert image.pixelColor(95, 95).name() == "#ff0000"
        image = self.draw_in_picture(lambda painter, width, height: QtTool.draw_picture(painter, (0, 0, width, height), picture, opacity=50))
        assert 126 <= image.pixelColor(50, 50).alpha() <= 129

        def fail(painter, width, height):
            raise ValueError("bad drawing")

        assert QtTool.create_picture(20, 10, fail) is None
        assert [str(error) for error in self.receivedErrors] == ["bad drawing"]
        assert QtTool.create_picture(0, 10, print) is None
        assert QtTool.create_picture(10, 10, None) is None

        # not enough memory
        with mock.patch.object(QPixmap, "isNull", return_value=True):
            assert QtTool.create_picture(10, 10, print) is None

        path = os.path.join(self.directory, "bad.png")
        with open(path, "w") as file:
            file.write("not a picture")
        for badPath in (path, "unknown.png", self.directory, None):
            assert QtTool.load_picture(badPath) is None

        def draw_bad(painter, width, height):
            assert QtTool.draw_picture(painter, (0, 0, 10, 10), None) == False
            assert QtTool.draw_picture(painter, None, picture) == False
            assert QtTool.draw_picture(painter, (0, 0, 10, 10), picture, opacity=-1) == False

        self.draw_in_picture(draw_bad)

    def test_other_threads(self):
        widget = QtTool.create_widget()
        results = []

        def use_window():
            results.append(QtTool.is_window_thread())
            results.append(QtTool.redraw_widget(widget))
            results.append(QtTool.create_widget())
            results.append(QtTool.start_timer(print, 1))
            results.append(QtTool.call_in_window(self.keep_gesture, "thread", threading.current_thread().name))

        thread = threading.Thread(target=use_window, name="worker")
        thread.start()
        thread.join()
        assert results == [False, False, None, None, True]
        assert self.wait_for(lambda: self.gestures == [("thread", "worker")]) == True

    def test_scroll_area(self):
        window = QtTool.create_window("test", 100, 100)
        area = QtTool.create_scroll_area(window)
        QtTool.place_widget(area, (0, 0, 100, 100))
        QtTool.show_widget(window)
        content = QtTool.get_scroll_content(area)
        assert (content.width(), content.height()) == (100, 100)
        assert QtTool.set_scroll_height(area, 300) == True
        QtTool.refresh_application()
        assert (content.width(), content.height()) == (100, 300)

        for height in ["1", -1, MAX_GRAPHIC_SIZE + 1]:
            assert QtTool.set_scroll_height(area, height) == False

        assert (QtTool.create_scroll_area(None), QtTool.get_scroll_content(window), QtTool.set_scroll_height(None, 1)) == (None, None, False)
        QtTool.delete_widget(window)

    def test_scroll_to_top(self):
        window = QtTool.create_window("test", 100, 100)
        area = QtTool.create_scroll_area(window)
        QtTool.place_widget(area, (0, 0, 100, 100))
        QtTool.show_widget(window)
        QtTool.set_scroll_height(area, 300)
        QtTool.refresh_application()
        area.verticalScrollBar().setValue(50)
        assert QtTool.get_scroll_content(area).y() == -50
        assert QtTool.scroll_to_top(area) == True
        assert QtTool.get_scroll_content(area).y() == 0
        assert QtTool.scroll_to_top(window) == False
        QtTool.delete_widget(window)

    def test_listen_drop(self):
        from PySide6.QtCore import QMimeData, QPointF, QUrl
        from PySide6.QtGui import QDragEnterEvent, QDropEvent

        # Qt announces another way to create these events, for a future version
        warnings.simplefilter("ignore", DeprecationWarning)
        received = []
        widget = QtTool.create_window("test", 100, 100)
        assert QtTool.listen_drop(widget, "print") == False
        assert QtTool.listen_drop(None, received.append) == False
        assert QtTool.listen_drop(widget, received.append) == True
        assert widget.acceptDrops() == True

        content = QMimeData()
        content.setUrls([QUrl.fromLocalFile(self.directory), QUrl("https://example.org/file")])
        values = (Qt.DropAction.CopyAction, content, Qt.MouseButton.LeftButton, Qt.KeyboardModifier.NoModifier)
        enter = QDragEnterEvent(QPoint(10, 10), *values)
        QApplication.sendEvent(widget, enter)
        assert enter.isAccepted() == True
        QApplication.sendEvent(widget, QDropEvent(QPointF(10, 10), *values))

        # the paths are given later, and an address of internet is never a path
        assert received == []
        assert self.wait_for(lambda: received != []) == True
        assert [os.path.normpath(path) for path in received[0]] == [os.path.normpath(self.directory)]

        # a text is not a file
        text = QMimeData()
        text.setText("hello")
        event = QDragEnterEvent(QPoint(10, 10), Qt.DropAction.CopyAction, text, Qt.MouseButton.LeftButton, Qt.KeyboardModifier.NoModifier)
        event.ignore()
        QApplication.sendEvent(widget, event)
        assert event.isAccepted() == False
        QtTool.delete_widget(widget)

    def test_choose_folder(self):
        with mock.patch("classes.tools.qtTools.qtTool.QFileDialog.getExistingDirectory", return_value=self.directory) as dialog:
            assert QtTool.choose_folder("Choose") == self.directory
            assert dialog.call_args.args == (None, "Choose")
            assert QtTool.choose_folder(1) == ""

    def test_touch_ended_by_a_scroll(self):
        widget = QtTool.create_window("test", 100, 100)
        assert QtTool.listen_touch(widget, self.keep_gesture) == True
        listener = widget.sennaTouchListener

        # Qt ends the touch very far from the screen when the finger begins to scroll: it is not a swipe
        listener.start_touch((50, 50))
        listener.end_touch((-16777215, -16777215))
        assert self.get_gestures_names() == ["press", "release"]
        QtTool.delete_widget(widget)

    def test_draw_border(self):
        picture = self.draw_in_picture(lambda painter, width, height: QtTool.draw_border(painter, (0, 0, width, height), "#ff0000", 4))
        assert picture.pixelColor(1, 50).name() == "#ff0000"
        assert picture.pixelColor(50, 50).alpha() == 0

        for values in [(None, (0, 0, 1, 1), "#ff0000"), (None, "a", "red")]:
            assert QtTool.draw_border(*values) == False

    def test_get_pixel_ratio(self):
        ratios = []
        QtTool.create_picture(10, 10, lambda painter, width, height: ratios.append(QtTool.get_pixel_ratio(painter)), 2)
        assert ratios == [2]
        assert QtTool.get_pixel_ratio(None) == 1

    def test_enable_and_delete_widget(self):
        window = QtTool.create_window("test", 100, 100)
        widget = QtTool.create_widget(window)
        QtTool.show_widget(window)
        assert (QtTool.enable_widget(widget, False), widget.isEnabled()) == (True, False)
        assert (QtTool.enable_widget(widget), widget.isEnabled()) == (True, True)
        assert (QtTool.enable_widget(widget, 1), QtTool.enable_widget(None)) == (False, False)
        assert (QtTool.delete_widget(widget), QtTool.delete_widget(None)) == (True, False)
        QtTool.delete_widget(window)

    """distant window methods"""
    def create_drawn_window(self):
        """
            method used for create a window with a red square, whose color can be changed
        """
        self.color = "#ff0000"
        window = QtTool.create_window("distant", 200, 150, drawMethod=lambda painter, width, height: QtTool.draw_rectangle(painter, (0, 0, width, height), "#000000"))
        square = QtTool.create_widget(window, drawMethod=lambda painter, width, height: QtTool.draw_rectangle(painter, (0, 0, width, height), self.color))
        QtTool.place_widget(square, (100, 70, 20, 20))
        QtTool.show_widget(window)
        self.addCleanup(QtTool.delete_widget, window)

        return window, square

    def test_draw_window_changes(self):
        window, square = self.create_drawn_window()
        listener = QtTool.listen_drawing(window)
        assert QtTool.draw_window_changes(listener) == [(0, 0, 200, 150)]
        assert QtTool.get_picture_size(listener.picture) == (200, 150)
        assert listener.picture.pixelColor(110, 80).name() == "#ff0000"
        assert QtTool.draw_window_changes(listener) == []

        # a new color: only its place is given
        self.color = "#00ff00"
        QtTool.redraw_widget(square)
        areas = []
        assert self.wait_for(lambda: areas.extend(QtTool.draw_window_changes(listener)) or areas != []) == True
        left, top, width, height = areas[0]
        assert (len(areas), width <= WEB_SQUARE_SIZE, height <= WEB_SQUARE_SIZE) == (1, True, True)
        assert left <= 100 and top <= 70 and left + width >= 120 and top + height >= 90
        assert listener.picture.pixelColor(110, 80).name() == "#00ff00"

        # drawn again with the same color: nothing to give
        QtTool.redraw_widget(square)
        self.wait_for(lambda: False, 0.05)
        assert QtTool.draw_window_changes(listener) == []

        # moved: its old place is drawn again
        QtTool.place_widget(square, (10, 10, 20, 20))
        self.wait_for(lambda: False, 0.05)
        assert QtTool.draw_window_changes(listener) != []
        assert [listener.picture.pixelColor(*point).name() for point in ((110, 80), (15, 15))] == ["#000000", "#00ff00"]

        # new size: all the picture is given
        assert QtTool.resize_widget(window, 220, 150) == True
        assert QtTool.draw_window_changes(listener) == [(0, 0, 220, 150)]
        assert (QtTool.stop_listen_drawing(listener), QtTool.stop_listen_drawing(None)) == (True, False)
        assert (QtTool.listen_drawing(square), QtTool.listen_drawing(None), QtTool.draw_window_changes(None)) == (None, None, [])
        assert (QtTool.resize_widget(None, 10, 10), QtTool.resize_widget(window, -1, 10)) == (False, False)

    def test_pictures_of_a_distant_window(self):
        def create(points):
            picture = QImage(200, 150, QImage.Format.Format_RGB32)
            picture.fill(QColor("#000000"))

            for point in points:
                picture.setPixelColor(*point, QColor("#ffffff"))

            return picture

        for points, areas in [([], []), ([(0, 0)], [(0, 0, 64, 64)]), ([(199, 149)], [(192, 128, 8, 22)]), ([(70, 10), (70, 70)], [(64, 0, 64, 128)]), ([(70, 10), (5, 70)], [(64, 0, 64, 64), (0, 64, 64, 64)])]:
            assert QtTool.get_changed_areas(create(points), create([])) == areas, points

        assert QtTool.get_changed_areas(create([(0, 0)]), create([]), 0) == []
        assert QtTool.get_changed_areas(create([]), None) == []
        assert QtTool.get_picture_size(None) == (0, 0)
        assert QtTool.compress_picture(create([]), (0, 0, 64, 64))[:2] == b"\xff\xd8"
        assert (QtTool.compress_picture(None, (0, 0, 1, 1)), QtTool.compress_picture(create([]), (0, 0, 64, 64), 101)) == (b"", b"")

    def test_give_touch(self):
        window = self.create_listened_widget()
        assert QtTool.give_touch(window, TOUCH_PRESS, (10, 10)) == True
        assert QtTool.give_touch(window, TOUCH_RELEASE, (10, 10)) == True
        assert self.get_gestures_names() == [TOUCH_PRESS, TOUCH_TAP, TOUCH_RELEASE]

        # the finger is used for something else: nothing is touched
        self.gestures.clear()
        QtTool.give_touch(window, TOUCH_PRESS, (10, 10))
        QtTool.give_touch(window, TOUCH_DRAG, (10, 40))
        QtTool.give_touch(window, TOUCH_CANCEL, (10, 40))
        assert self.get_gestures_names() == [TOUCH_PRESS, TOUCH_DRAG, TOUCH_RELEASE]

        for values in ((None, TOUCH_PRESS, (1, 1)), (window, "other", (1, 1)), (window, TOUCH_PRESS, (1, None))):
            assert QtTool.give_touch(*values) == False

    def test_keyboard_text_field(self):
        window = QtTool.create_window("keyboard", 200, 150)
        self.addCleanup(QtTool.delete_widget, window)
        texts, returned = ([], [])
        field = QtTool.create_text_field(window, "ac", maxLength=4, changeMethod=texts.append)
        QtTool.set_return_method(field, lambda: returned.append(1))
        assert (QtTool.is_text_field(field), QtTool.is_text_field(window), QtTool.is_text_field(None)) == (True, False, False)

        # the place of the cursor and the selected text are respected
        field.setCursorPosition(1)
        assert (QtTool.add_text_in_field(field, "b"), field.text()) == (True, "abc")
        field.selectAll()
        assert (QtTool.add_text_in_field(field, "long text"), field.text(), QtTool.add_text_in_field(field, "x")) == (True, "long", True)
        assert (QtTool.erase_in_field(field), field.text(), texts) == (True, "lon", ["abc", "long", "lon"])
        field.setCursorPosition(0)
        assert (QtTool.erase_in_field(field), len(texts)) == (True, 3)
        assert (QtTool.press_return_in_field(field), returned) == (True, [1])

        assert (QtTool.is_text_field_number(field), QtTool.set_text_field_number(field), QtTool.is_text_field_number(field)) == (False, True, True)
        assert (QtTool.set_text_field_number(field, False), QtTool.is_text_field_number(field)) == (True, False)
        QtTool.enable_widget(field, False)
        assert QtTool.add_text_in_field(field, "a") == QtTool.erase_in_field(field) == QtTool.press_return_in_field(field) == False
        assert QtTool.add_text_in_field(window, "a") == QtTool.add_text_in_field(field, 1) == QtTool.set_text_field_number(window) == QtTool.is_text_field_number(window) == False

    def test_listen_text_fields(self):
        received, keys = ([], [])
        window = QtTool.create_window("fields", 200, 150)
        self.addCleanup(QtTool.delete_widget, window)
        first, second = [QtTool.create_text_field(window) for number in range(2)]
        QtTool.place_widget(second, (0, 50, 100, 30))
        QtTool.show_widget(window)
        window.activateWindow()
        listener = QtTool.listen_text_fields(lambda field, isFinger: received.append((field, isFinger)), lambda: keys.append(1))
        QtTool.give_focus(first)
        QTest.qWait(50)
        assert received[-1] == (first, False)
        QTest.mouseClick(second, Qt.MouseButton.LeftButton)
        QtTool.refresh_application()
        assert received[-2:] == [(second, False), (second, False)]

        # the finger: Qt says that the touch comes from a touch screen
        screen = QTest.createTouchDevice()
        event = QMouseEvent(QEvent.Type.MouseButtonPress, QPointF(5, 5), QPointF(5, 5), Qt.MouseButton.LeftButton, Qt.MouseButton.LeftButton, Qt.KeyboardModifier.NoModifier, screen)
        QApplication.sendEvent(second, event)
        QtTool.refresh_application()
        assert received[-1] == (second, True)
        QTest.keyClick(second, Qt.Key.Key_A)
        assert keys == [1]

        # the last field is deleted: nobody writes anymore
        QtTool.enable_widget(first, False)
        QtTool.delete_widget(second)
        QTest.qWait(50)
        assert received[-1] == (None, False)
        QtTool.enable_widget(first, True)
        QtTool.give_focus(first)
        QtTool.refresh_application()
        count = len(received)
        assert (QtTool.stop_listen_text_fields(listener), QtTool.stop_listen_text_fields(None)) == (True, False)
        QTest.mouseClick(first, Qt.MouseButton.LeftButton)
        QtTool.refresh_application()
        assert len(received) == count
        assert QtTool.listen_text_fields(1) is QtTool.listen_text_fields(print, 1) is None

    def test_show_field_above(self):
        window = QtTool.create_window("above", 200, 300)
        self.addCleanup(QtTool.delete_widget, window)
        QtTool.show_widget(window)
        area = QtTool.create_scroll_area(window)
        QtTool.place_widget(area, (0, 0, 200, 300))
        QtTool.show_widget(area)
        QtTool.set_scroll_height(area, 600)
        QtTool.refresh_application()
        scrolled = QtTool.create_text_field(QtTool.get_scroll_content(area))
        QtTool.place_widget(scrolled, (0, 500, 100, 40))
        QtTool.show_widget(scrolled)
        alone = QtTool.create_text_field(window)
        QtTool.place_widget(alone, (0, 250, 100, 40))

        for field in [scrolled, alone]:
            assert QtTool.show_field_above(window, field, 120, 10) == True
            assert field.mapTo(window, QPoint(0, field.height())).y() <= 110

        # already visible: nothing moves
        QtTool.place_widget(alone, (0, 10, 100, 40))
        assert (QtTool.show_field_above(window, alone, 120), alone.y()) == (True, 10)
        assert QtTool.show_field_above(window, None, 120) == QtTool.show_field_above(window, alone, -1) == QtTool.show_field_above(alone, window, 10) == False

    def test_distant_text_fields(self):
        window = QtTool.create_window("distant", 200, 150)
        texts = []
        field = QtTool.create_text_field(window, "one", maxLength=5, changeMethod=texts.append)
        QtTool.place_widget(field, (10, 20, 100, 30))
        hiddenField = QtTool.create_text_field(window, "secret", isHidden=True)
        QtTool.show_widget(window)
        self.addCleanup(QtTool.delete_widget, window)
        assert QtTool.get_text_fields(window) == [field, hiddenField]
        assert QtTool.describe_text_field(window, field) == {"area": [10, 20, 100, 30], "isHidden": False, "isEmpty": False, "text": "one"}
        assert QtTool.describe_text_field(window, hiddenField)["text"] == ""
        assert (QtTool.write_text_field(field, "one"), QtTool.write_text_field(field, "long text")) == (True, True)
        assert texts == ["long "]
        QtTool.enable_widget(field, False)
        assert QtTool.write_text_field(field, "two") == False
        assert (QtTool.get_text_fields(window), QtTool.describe_text_field(window, field)) == ([hiddenField], {})
        assert (QtTool.write_text_field(None, "a"), QtTool.write_text_field(hiddenField, 1), QtTool.get_text_fields(None)) == (False, False, [])

    def test_is_field_reachable(self):
        window = QtTool.create_window("fields", 200, 150)
        field = QtTool.create_text_field(window, "one")
        QtTool.place_widget(field, (10, 20, 100, 30))
        QtTool.show_widget(window)
        self.addCleanup(QtTool.delete_widget, window)
        assert QtTool.is_field_reachable(window, field) == True
        # another element above it, then out of the window
        cover = QtTool.create_widget(window)
        QtTool.place_widget(cover, (0, 0, 200, 150))
        QtTool.show_widget(cover)
        assert QtTool.is_field_reachable(window, field) == False
        QtTool.show_widget(cover) and cover.hide()
        QtTool.place_widget(field, (10, -60, 100, 30))
        assert QtTool.is_field_reachable(window, field) == QtTool.is_field_reachable(window, None) == QtTool.is_field_reachable(None, field) == False

    def test_give_wheel(self):
        window = QtTool.create_window("wheel", 200, 150)
        area = QtTool.create_scroll_area(window)
        QtTool.place_widget(area, (0, 0, 200, 150))
        QtTool.show_widget(window)
        self.addCleanup(QtTool.delete_widget, window)
        # nothing to scroll
        assert QtTool.give_wheel(window, 50, (10, 10)) == False
        QtTool.set_scroll_height(area, 1000)
        QtTool.refresh_application()
        assert QtTool.give_wheel(window, 50, (10, 10)) == True
        assert area.verticalScrollBar().value() == 50
        QtTool.give_wheel(window, -500, (10, 10))
        assert area.verticalScrollBar().value() == 0
        for values in [(None, 1, (1, 1)), (window, "1", (1, 1)), (window, 1, "a"), (window, 1, (900, 900))]:
            assert QtTool.give_wheel(*values) == False

    def test_arrows(self):
        window = QtTool.create_window("arrows", 200, 150)
        arrows = []
        # never shown: it receives no key
        assert (QtTool.listen_arrows(window, arrows.append), QtTool.give_arrow(window, "left")) == (None, False)
        field = QtTool.create_text_field(window, "one")
        QtTool.show_widget(window)
        self.addCleanup(QtTool.delete_widget, window)
        assert QtTool.listen_arrows(window, None) is None
        assert QtTool.listen_arrows(window, arrows.append) is not None

        for arrow in ("left", "right", "up", "down"):
            assert QtTool.give_arrow(window, arrow) == True

        assert arrows == ["left", "right", "up", "down"]
        assert (QtTool.give_arrow(window, "other"), QtTool.give_arrow(None, "left")) == (False, False)
        # in a field, the arrows move the cursor
        with mock.patch("classes.tools.qtTools.qtTool.QApplication.focusWidget", return_value=field):
            QtTool.give_arrow(window, "left")
        assert len(arrows) == 4

    def test_grab_widget(self):
        window = QtTool.create_window("grab", 200, 150, drawMethod=lambda painter, width, height: QtTool.draw_rectangle(painter, (0, 0, width, height), "#ff0000"))
        QtTool.show_widget(window)
        self.addCleanup(QtTool.delete_widget, window)
        listener = QtTool.listen_drawing(window)
        self.addCleanup(QtTool.stop_listen_drawing, listener)
        # the listener stops the drawings of Qt: not the ones of a picture
        picture = QtTool.grab_widget(window).toImage()
        assert picture.pixelColor(picture.width() // 2, picture.height() // 2).name() == "#ff0000"
        assert (listener.isDrawing, QtTool.grab_widget(None)) == (False, None)

    def test_focus_and_raise(self):
        window = QtTool.create_window("test", 200, 100)
        assert QtTool.raise_widget(window) == QtTool.give_focus(window) == True
        assert QtTool.raise_widget(None) == QtTool.give_focus("bad") == False
        QtTool.close_widget(window)

    def test_blurred_picture(self):
        window = QtTool.create_window("test", 200, 100)
        picture = QtTool.create_blurred_picture(window)
        assert (picture.width() / picture.height(), picture.isNull()) == (2, False)
        for values in [(None,), (window, 0), (window, GRAPHIC_BLUR_MAX_STRENGTH + 1), (window, "1")]:
            assert QtTool.create_blurred_picture(*values) is None
        # a window without size can not be drawn
        window.setFixedSize(0, 0)
        assert QtTool.create_blurred_picture(window) is None
        QtTool.close_widget(window)

    def test_activity(self):
        received = []
        window = QtTool.create_window("test", 200, 100)
        QtTool.show_widget(window)
        listener = QtTool.listen_activity(lambda: received.append(1))
        QTest.mouseClick(window, Qt.MouseButton.LeftButton)
        QTest.keyClick(window, Qt.Key.Key_A)
        count = len(received)
        assert count >= 3

        # the first movement only gives the place of the mouse, and the same place is not an activity
        listener.lastPlace = None
        for place in [(1, 1), (1, 1), (50, 50)]:
            QApplication.sendEvent(window, QMouseEvent(QEvent.Type.MouseMove, QPointF(*place), QPointF(*place), Qt.MouseButton.NoButton, Qt.MouseButton.NoButton, Qt.KeyboardModifier.NoModifier))
        assert len(received) == count + 1

        assert QtTool.stop_listen_activity(listener) == True
        QTest.keyClick(window, Qt.Key.Key_A)
        assert len(received) == count + 1
        assert QtTool.listen_activity("bad") is None
        assert QtTool.stop_listen_activity(None) == False
        QtTool.close_widget(window)

    def test_vector_picture(self):
        path = os.path.join(self.directory, "icon.svg")
        with open(path, "w") as file:
            file.write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 10 10"><rect width="10" height="10" fill="currentColor"/></svg>')
        picture = QtTool.load_vector_picture(path, "#ff0000")
        image = self.draw_in_picture(lambda painter, width, height: QtTool.draw_vector_picture(painter, (0, 0, width, height), picture))
        assert image.pixelColor(50, 50).name() == "#ff0000"
        assert QtTool.draw_vector_picture(None, (0, 0, 1, 1), picture) == False

        for content in [b"text", b"\xff\xfe\x00"]:
            with open(path, "wb") as file:
                file.write(content)
            assert QtTool.load_vector_picture(path, "#ff0000") is None
        assert QtTool.load_vector_picture("unknown.svg", "#ff0000") is QtTool.load_vector_picture(path, "bad") is None

    def test_return_method(self):
        received = []
        window = QtTool.create_window("test", 200, 100)
        assert QtTool.set_return_method(window, print) == False
        QtTool.close_widget(window)

class Test_qtTool_without_qt_u(unittest.TestCase):
    """
        testing class of the QtTool on a computer without Qt

            test list:
                failure values
    """

    def test_failure_values(self):
        # the file is loaded a second time, under another name: python can not find PySide6
        path = sys.modules[QtTool.__module__].__file__
        specification = importlib.util.spec_from_file_location("qtToolWithoutQt", path)
        module = importlib.util.module_from_spec(specification)

        with mock.patch.dict(sys.modules, {"PySide6": None}):
            specification.loader.exec_module(module)

        tool = module.QtTool
        assert tool().isConform == True
        assert tool.is_qt_installed() == False
        assert tool.get_qt_version() == ""
        assert tool.create_application() == False
        assert tool.run_application() == GRAPHIC_FAILURE_CODE
        assert (tool.get_screen_size(), tool.get_widget_size(None), tool.get_text_size("a", 10)) == ((0, 0), (0, 0), (0, 0))
        assert tool.get_font_family(["a"]) == ""

        for result in (tool.is_application_created(), tool.is_window_thread(), tool.is_touch_screen_available(), tool.stop_application(), tool.refresh_application(),
                       tool.call_in_window(print), tool.stop_timer(None), tool.show_widget(None), tool.listen_touch(None, print), tool.draw_rectangle(None, (0, 0, 1, 1), "#ffffff"),
                       tool.draw_text(None, (0, 0, 1, 1), "a", "#ffffff"), tool.draw_picture(None, (0, 0, 1, 1), None), tool.check_painter_conformity(None), tool.check_widget_conformity(None),
                       tool.stop_listen_drawing(None), tool.resize_widget(None, 1, 1), tool.give_touch(None, TOUCH_PRESS, (1, 1)), tool.write_text_field(None, "a")):
            assert result == False
        for result in (tool.create_widget(), tool.create_window("a"), tool.start_timer(print, 1), tool.create_picture(1, 1, print), tool.load_picture(path), tool.get_color("#ffffff"), tool.get_font(10), tool.listen_drawing(None)):
            assert result is None
        assert (tool.draw_window_changes(None), tool.get_text_fields(None), tool.describe_text_field(None, None), tool.compress_picture(None, (0, 0, 1, 1))) == ([], [], {}, b"")
