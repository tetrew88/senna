"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.inputs.windowCard import *
from tests.commons.commonElementTests_u import *

class Test_windowCard_u(CommonElementTests_u, unittest.TestCase):
    """
        testing class of the WindowCard

            heritage:
                CommonElementTests_u

            test list (in addition to the inherited tests):
                gestures without widget
                picture
    """

    coreClass = WindowCard

    def test_gestures_without_widget(self):
        received = []
        self.instance.set_change_method(received.append)
        self.instance.receive_gesture(TOUCH_DRAG, (1, 1))
        self.instance.receive_gesture(TOUCH_PRESS, (1, 90))
        self.instance.receive_gesture(TOUCH_DRAG, (1, 50))
        assert self.instance.get_offset() == 40
        assert self.instance.remove_widget() == False
        assert (self.instance.get_offset(), received) == (0, [])

    def test_picture(self):
        picture = QtTool.create_picture(200, 100, lambda painter, width, height: QtTool.draw_rectangle(painter, (0, 0, width, height), "#ff0000"))
        self.instance.set_icon(GraphicElement.get_icon_path("timer"))
        image = self.draw_in_picture(self.instance.draw, 300, 248)
        assert self.instance.get_part("emptyIcon").elementIsVisible == True
        assert image.pixelColor(150, 142).name() != "#ff0000"

        # asked again after the first drawing: the card shows the new picture
        self.instance.set_picture(picture)
        assert self.draw_in_picture(self.instance.draw, 300, 248).pixelColor(150, 142).name() == "#ff0000"

        # wider than the place: it keeps its shape, in the middle
        card = WindowCard(elementName="card", readOnly=False)
        card.set_picture(picture)
        image = self.draw_in_picture(card.draw, 300, 248)
        assert card.get_part("emptyIcon").elementIsVisible == False
        assert image.pixelColor(150, 142).name() == "#ff0000"
        assert image.pixelColor(150, 230).name() != "#ff0000"
        # no place for the picture
        assert self.draw_in_picture(card.draw, 20, 20) is not None
