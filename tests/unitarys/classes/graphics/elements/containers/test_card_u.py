"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.containers.card import *
from tests.commons.commonElementTests_u import *

class Test_card_u(CommonElementTests_u, unittest.TestCase):
    """
        testing class of the Card

            heritage:
                CommonElementTests_u

            test list (in addition to the inherited tests):
                place parts
                get content area
    """

    coreClass = Card
    values = {"cardTitle": "Light", "cardLightColor": "accent"}
    badValues = {"cardTitle": [1, None], "cardLightColor": ["#12", 1]}

    def test_place_parts(self):
        self.instance.place_parts(200, 100)
        assert self.instance.get_part("title").partText == "Light"
        assert self.instance.get_part("light").elementIsVisible == True

        GraphicElement.set_graphic_theme(GraphicTheme(themeOptions={"upperTitle": True}))
        self.instance.cardLightColor = ""
        self.instance.place_parts(200, 100)
        assert self.instance.get_part("title").partText == "LIGHT"
        assert self.instance.get_part("light").elementIsVisible == False

    def test_get_content_area(self):
        margin = GRAPHIC_THEME_SIZES["margin"] + GRAPHIC_SHADOW_SIZE
        assert self.instance.get_content_area(300, 200) == (margin, margin + GRAPHIC_LINE_HEIGHT, 300 - 2 * margin, 200 - 2 * margin - GRAPHIC_LINE_HEIGHT)
        self.instance.cardTitle = ""
        assert self.instance.get_content_area(300, 200) == (margin, margin, 300 - 2 * margin, 200 - 2 * margin)
