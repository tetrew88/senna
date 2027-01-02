"""extra import"""
import unittest
from PySide6.QtCore import QPoint, Qt
from PySide6.QtTest import QTest

"""core imports"""
from classes.graphics.elements.containers.graphicWindow import GraphicWindow
from classes.graphics.elements.containers.topPanel import *
from tests.commons.commonElementTests_f import *

class Test_topPanel_f(CommonElementTests_f, unittest.TestCase):
    """
        functional testing class of the TopPanel

            heritage:
                CommonElementTests_f

            test list (in addition to the inherited tests):
                open, push and close
                close with a real mouse, which finds itself the widget under it
    """

    coreClass = TopPanel

    def test_scenario_open_and_close(self):
        window = GraphicWindow(elementName="window", readOnly=False)
        window.create_widget()
        QtTool.show_widget(window.get_widget())
        QtTool.resize_widget(window.get_widget(), 800, 600)
        grid = ElementGrid(elementName="grid", readOnly=False)
        self.instance.replace_elements([grid])
        self.instance.set_close_method(window.hide_cover)
        assert window.show_cover(self.instance) == True
        self.instance.open_panel()
        assert self.wait_for(lambda: self.instance.get_visible_part() == 1) == True
        assert grid.get_widget().y() == 0

        # pushed a little: it comes back
        height = self.instance.get_panel_height(800, 600)
        self.instance.receive_gesture(TOUCH_PRESS, (400, height))
        self.instance.receive_gesture(TOUCH_DRAG, (400, height * 0.9))
        assert round(self.instance.get_visible_part(), 2) == 0.9
        self.instance.receive_gesture(TOUCH_RELEASE, (400, height * 0.9))
        assert self.wait_for(lambda: self.instance.get_visible_part() == 1) == True

        # pushed enough: it closes
        self.instance.receive_gesture(TOUCH_PRESS, (400, height))
        self.instance.receive_gesture(TOUCH_DRAG, (400, height * 0.5))
        self.instance.receive_gesture(TOUCH_RELEASE, (400, height * 0.5))
        assert self.wait_for(lambda: window.get_cover() is None) == True

        # a touch outside closes it too
        assert window.show_cover(self.instance) == True
        self.instance.open_panel()
        assert self.wait_for(lambda: self.instance.get_visible_part() == 1) == True
        self.instance.receive_gesture(TOUCH_TAP, (400, 590))
        assert self.wait_for(lambda: window.get_cover() is None) == True
        window.remove_widget()

    def use_mouse(self, window, points: list):
        """
            method used for simulate a real mouse: Qt gives the events to the widget under the first point
        """
        widget = window.childAt(QPoint(*points[0])) or window
        places = [widget.mapFrom(window, QPoint(*point)) for point in points]
        QTest.mousePress(widget, Qt.MouseButton.LeftButton, Qt.KeyboardModifier.NoModifier, places[0])

        for place in places[1:]:
            QTest.mouseMove(widget, place)

        QTest.mouseRelease(widget, Qt.MouseButton.LeftButton, Qt.KeyboardModifier.NoModifier, places[-1])

    def test_scenario_close_with_mouse(self):
        window = GraphicWindow(elementName="window", readOnly=False)
        window.create_widget()
        QtTool.show_widget(window.get_widget())
        QtTool.resize_widget(window.get_widget(), 800, 600)
        self.instance.replace_elements([ElementGrid(elementName="grid", elementRows=2, readOnly=False)])
        self.instance.set_close_method(window.hide_cover)
        bottom = int(self.instance.get_panel_height(800, 600)) - 8

        # outside, on the line, pushed by the line
        for points in [[(400, 590)], [(400, bottom)], [(400, bottom), (400, bottom // 2), (400, 5)]]:
            assert window.show_cover(self.instance) == True
            self.instance.open_panel()
            assert self.wait_for(lambda: self.instance.get_visible_part() == 1) == True
            # an empty place of a section: nothing
            self.use_mouse(window.get_widget(), [(400, 40)])
            assert self.wait_for(lambda: window.get_cover() is None, 0.5) == False
            self.use_mouse(window.get_widget(), points)
            assert self.wait_for(lambda: window.get_cover() is None) == True

        window.remove_widget()
