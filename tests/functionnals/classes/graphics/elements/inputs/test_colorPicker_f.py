"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.inputs.colorPicker import *
from tests.commons.commonElementTests_f import *

class Test_colorPicker_f(CommonElementTests_f, unittest.TestCase):
    """
        functional testing class of the ColorPicker

            heritage:
                CommonElementTests_f

            test list (in addition to the inherited tests):
                touch
                last color
                scrolled window
    """

    coreClass = ColorPicker
    values = {"pickerColor": "#ff8800", "pickerHasBrightness": False, "pickerColors": ["#ff0000", "#00ff00", "#ff8800"]}

    def show(self, **values):
        """
            method used for show a palette of 200 x 300 pixels: the wheel is at the top
        """
        window = QtTool.create_window("test", 400, 400)
        QtTool.show_widget(window)
        self.instance.update({"elementArea": [0, 0, 200, 300], "pickerHasBrightness": True} | values)
        self.instance.create_widget(window)

        return window

    def get_center(self, name: str):
        left, top, width, height = self.instance.get_places(200, 300)[name]

        return left + width / 2, top + height / 2

    def test_scenario_touch(self):
        received = []
        window = self.show()
        self.instance.set_change_method(received.append)
        x, y = self.get_center("wheel")

        # the finger leaves the wheel: the nearest color is chosen
        self.instance.receive_gesture(TOUCH_PRESS, (x, y))
        assert self.instance.is_touched() == True
        self.instance.receive_gesture(TOUCH_DRAG, (x + 500, y))
        self.instance.receive_gesture(TOUCH_DRAG, (x - 500, y))
        self.instance.receive_gesture(TOUCH_DRAG, (x - 600, y))
        self.instance.receive_gesture(TOUCH_RELEASE, (x - 600, y))
        assert received == ["#ffffff", "#ff0000", "#00ffff"]
        assert self.instance.is_touched() == False

        # brightness: a black color keeps its place on the wheel
        x, y = self.get_center("line")
        self.instance.receive_gesture(TOUCH_PRESS, (x, y))
        self.instance.receive_gesture(TOUCH_DRAG, (-500, y))
        self.instance.receive_gesture(TOUCH_DRAG, (500, y))
        self.instance.receive_gesture(TOUCH_RELEASE, (500, y))
        assert received[3:] == ["#008080", "#000000", "#00ffff"]

        # a black color takes back its light when the wheel is touched
        self.instance.pickerColor = "#000000"
        x, y = self.get_center("wheel")
        self.instance.receive_gesture(TOUCH_PRESS, (x + 500, y))
        assert self.instance.pickerColor == "#000000"
        self.instance.receive_gesture(TOUCH_PRESS, (x + 70, y))
        self.instance.receive_gesture(TOUCH_DRAG, (x + 500, y))
        self.instance.receive_gesture(TOUCH_RELEASE, (x + 500, y))
        assert self.instance.pickerColor == "#ff0000"
        QtTool.close_widget(window)

    def test_scenario_last_color(self):
        # a light bulb only wants the last color, and does not move the circle under the finger
        received = []
        window = self.show()
        self.instance.set_gesture_method(TOUCH_RELEASE, lambda picker: received.append(picker.pickerColor))
        x, y = self.get_center("color1")
        QTest.mouseClick(self.instance.get_widget(), Qt.MouseButton.LeftButton, pos=QPoint(round(x), round(y)))
        assert received == ["#00ff00"]

        # hidden under the finger: the touch is ended
        QTest.mousePress(self.instance.get_widget(), Qt.MouseButton.LeftButton, pos=QPoint(round(x), round(y)))
        assert self.instance.is_touched() == True
        self.instance.elementIsVisible = False
        assert self.instance.is_touched() == False
        QtTool.close_widget(window)

    def test_scenario_scrolled_window(self):
        # the finger goes up and down on the wheel: the window does not move
        window = GraphicElement.get_element_class("GraphicWindow")(windowTitle="House", windowWidth=300, windowHeight=300, containerColumns=1, readOnly=False)
        self.instance.update({"elementRows": 1, "pickerHasBrightness": False, "pickerColors": []})
        window.add_element(self.instance)

        for number in range(4):
            window.add_element(GraphicElement.get_element_class("Label")(elementName=str(number), readOnly=False))

        window.open()
        QtTool.refresh_application()
        content = window.get_content_widget()
        screen = window.get_widget().windowHandle()
        assert content.height() > window.get_widget().height()
        assert QTest.qWaitForWindowExposed(screen) == True
        widget = self.instance.get_widget()
        point = widget.mapTo(window.get_widget(), widget.rect().center())
        QTest.mousePress(screen, Qt.MouseButton.LeftButton, pos=point)

        for distance in range(5, 80, 5):
            QTest.mouseMove(screen, QPoint(point.x(), point.y() - distance))
            QTest.qWait(10)

        assert content.y() == 0
        # above the center of the wheel: between yellow and green, and not white anymore
        hue, saturation, brightness = self.instance.get_shade()
        assert 0.2 < hue < 0.3 and saturation > 0.5
        QTest.mouseRelease(screen, Qt.MouseButton.LeftButton, pos=QPoint(point.x(), point.y() - 80))

        # after this touch, the window scrolls again from another element
        label = window.get_element("0").get_widget()
        point = label.mapTo(window.get_widget(), label.rect().center())
        point.setY(min(point.y(), 290))
        QTest.mousePress(screen, Qt.MouseButton.LeftButton, pos=point)
        distance = 0

        while content.y() == 0 and distance < 1000:
            distance += 5
            QTest.mouseMove(screen, QPoint(point.x(), point.y() - distance))
            QTest.qWait(20)

        assert content.y() < 0
        QTest.mouseRelease(screen, Qt.MouseButton.LeftButton, pos=QPoint(point.x(), point.y() - distance))
        window.close()
