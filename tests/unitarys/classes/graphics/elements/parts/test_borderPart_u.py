"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.parts.borderPart import *
from tests.commons.commonElementTests_u import *

class Test_borderPart_u(CommonElementTests_u, unittest.TestCase):
    """
        testing class of the BorderPart

            heritage:
                CommonElementTests_u

            test list (in addition to the inherited tests):
                draw part
    """

    coreClass = BorderPart
    values = {"partIsForced": True}
    badValues = {"partIsForced": [1, "True"]}

    def test_draw_part(self):
        part = self.create(elementArea=[0, 0, 200, 100], partColor="#ff0000", partRadius=0, partIsForced=False, partOpacity=100)
        draw = lambda: self.get_colors(self.draw_in_picture(lambda painter, width, height: part.draw_part(painter), 200, 100))
        assert draw() == set()
        part.partIsForced = True
        assert draw() == {"#ff0000"}
        part.partIsForced = False
        GraphicElement.set_graphic_theme(GraphicTheme(themeOptions={"border": True, "corners": True}))
        assert "#ff0000" in draw()
        assert GRAPHIC_THEME_COLORS["accent"] in draw()
