"""extra import"""
import unittest
from PySide6.QtCore import QPoint, Qt
from PySide6.QtTest import QTest

"""core imports"""
from classes.graphics.elements.inputs.windowCard import *
from tests.commons.commonElementTests_f import *

class Test_windowCard_f(CommonElementTests_f, unittest.TestCase):
    """
        functional testing class of the WindowCard

            heritage:
                CommonElementTests_f

            test list (in addition to the inherited tests):
                real mouse: touch, cross, pushed a little, pushed enough
    """

    coreClass = WindowCard

    def push(self, distance: int):
        """
            method used for push the card with a real mouse: the place of the mouse is the one of the window, the card moves under it
        """
        widget = self.instance.get_widget()
        start = widget.mapTo(self.window, QPoint(100, 120))
        QTest.mousePress(widget, Qt.MouseButton.LeftButton, Qt.KeyboardModifier.NoModifier, QPoint(100, 120))

        for step in range(1, 11):
            QTest.mouseMove(widget, widget.mapFrom(self.window, QPoint(start.x(), start.y() - distance * step // 10)))

        QTest.mouseRelease(widget, Qt.MouseButton.LeftButton, Qt.KeyboardModifier.NoModifier, widget.mapFrom(self.window, QPoint(start.x(), start.y() - distance)))

    def test_scenario_mouse(self):
        received = []
        self.window = QtTool.create_window("windows", 400, 400)
        self.instance.update({"elementArea": [20, 100, 300, 200], "inputText": "Timer"})
        self.instance.set_change_method(received.append)
        self.instance.create_widget(self.window)
        QtTool.show_widget(self.window)
        QtTool.refresh_application()
        widget = self.instance.get_widget()

        QTest.mouseClick(widget, Qt.MouseButton.LeftButton, Qt.KeyboardModifier.NoModifier, QPoint(100, 120))
        assert received == [WINDOW_CARD_OPEN]

        # pushed a little: it comes back, pushed down: nothing
        self.push(30)
        assert self.instance.get_offset() == 30
        assert self.wait_for(lambda: self.instance.get_offset() == 0) == True
        self.push(-80)
        assert (self.instance.get_offset(), widget.y(), received) == (0, 100, [WINDOW_CARD_OPEN])

        # pushed enough: it leaves, then asks to close
        self.push(90)
        assert self.wait_for(lambda: len(received) == 2) == True
        assert (received[1], widget.y()) == (WINDOW_CARD_CLOSE, -100)

        # the cross, only one time
        self.instance.create_widget(self.window)
        widget = self.instance.get_widget()
        QtTool.show_widget(widget)

        for number in range(2):
            QTest.mouseClick(widget, Qt.MouseButton.LeftButton, Qt.KeyboardModifier.NoModifier, QPoint(285, 20))

        self.push(50)
        assert self.wait_for(lambda: len(received) == 3) == True
        assert received[2] == WINDOW_CARD_CLOSE
        QtTool.delete_widget(self.window)
