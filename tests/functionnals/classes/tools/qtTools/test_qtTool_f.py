"""extra import"""
import threading
import unittest

"""core imports"""
from tests.commons.testHelpers.testGraphics import *
from tests.commons.commonToolTests_f import *

if QT_IS_INSTALLED:
    from PySide6.QtWidgets import QScrollArea

@unittest.skipIf(QT_IS_INSTALLED == False, QT_MISSING_TEXT)
class Test_qtTool_f(GraphicTests, CommonToolTests_f, unittest.TestCase):
    """
        functional testing class of the QtTool

            heritage:
                GraphicTests
                CommonToolTests_f

            test scenarios (in addition to the inherited scenarios):
                1. A window shows a gauge, its value is given by another thread, then the user closes it
                2. The user touches a button on a card with a real touch screen: only the button receives the gesture
                3. The user scrolls a list with the finger: the button under the finger is not tapped
    """

    coreClass = QtTool

    def setUp(self):
        GraphicTests.setUp(self)
        self.baseData = {"id": 5, "toolId": 12, "toolConfig": {"screen": "kitchen"}, "readOnly": False, "tags": ["qt"], "priority": 1}

    def test_scenario_gauge_and_thread(self):
        values = {"temperature": 0}
        colors = []

        def draw(painter, width, height):
            QtTool.draw_rectangle(painter, (0, 0, width, height), "#0b0c0f")
            QtTool.draw_arc(painter, (0, 0, width, height), "#ff8a3d", values["temperature"])

        window = QtTool.create_window("gauge", 100, 100, drawMethod=draw, closeMethod=QtTool.stop_application)

        def show_temperature(value):
            values["temperature"] = value
            QtTool.redraw_widget(window)
            colors.append(window.grab().toImage().pixelColor(5, 50).name())
            QtTool.close_widget(window)

        def read_sensor():
            QtTool.call_in_window(show_temperature, 80)

        QtTool.show_widget(window)
        colors.append(window.grab().toImage().pixelColor(5, 50).name())
        thread = threading.Thread(target=read_sensor)
        thread.start()
        assert QtTool.run_application() == 0
        thread.join()
        assert colors == ["#0b0c0f", "#ff8a3d"]
        assert self.receivedErrors == []

    def touch(self, window, points: list):
        """
            method used for simulate a finger on a touch screen, from the first point to the last one
        """
        device = QTest.createTouchDevice()
        QTest.touchEvent(window, device).press(0, QPointF(*points[0]).toPoint(), window).commit()

        for point in points[1:]:
            QTest.qWait(20)
            QTest.touchEvent(window, device).move(0, QPointF(*point).toPoint(), window).commit()

        QTest.touchEvent(window, device).release(0, QPointF(*points[-1]).toPoint(), window).commit()

    def test_scenario_button_on_a_card(self):
        cardGestures = []
        card = QtTool.create_window("card", 300, 200)
        button = QtTool.create_widget(card)
        QtTool.place_widget(button, (100, 100, 80, 50))
        QtTool.listen_touch(card, lambda gesture, point: cardGestures.append(gesture))
        QtTool.listen_touch(button, self.keep_gesture)
        QtTool.show_widget(card)
        QtTool.refresh_application()

        self.touch(card, [(110, 120)])
        assert self.gestures == [("press", (10, 20)), ("tap", (10, 20)), ("release", (10, 20))]
        assert cardGestures == []

        self.touch(card, [(20, 20)])
        assert cardGestures == ["press", "tap", "release"]
        assert len(self.gestures) == 3

    def test_scenario_scroll_a_list(self):
        area = QScrollArea()
        content = QtTool.create_widget()
        content.setFixedSize(200, 2000)
        button = QtTool.create_widget(content)
        QtTool.place_widget(button, (0, 0, 200, 300))
        QtTool.listen_touch(button, self.keep_gesture)
        area.setWidget(content)
        QtTool.place_widget(area, (0, 0, 220, 300))
        assert QtTool.enable_touch_scroll(area.viewport()) == True
        QtTool.show_widget(area)
        QtTool.refresh_application()

        self.touch(area, [(50, 250), (50, 220), (50, 180), (50, 140), (50, 100), (50, 60)])
        assert self.wait_for(lambda: area.verticalScrollBar().value() > 50) == True
        assert "tap" not in self.get_gestures_names()
        assert not any(name.startswith("swipe") for name in self.get_gestures_names())
