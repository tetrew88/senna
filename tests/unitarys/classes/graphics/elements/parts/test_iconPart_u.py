"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.parts.iconPart import *
from tests.commons.commonElementTests_u import *

class Test_iconPart_u(CommonElementTests_u, unittest.TestCase):
    """
        testing class of the IconPart

            heritage:
                CommonElementTests_u

            test list (in addition to the inherited tests):
                picture
                character
    """

    coreClass = IconPart
    values = {"partPicturePath": ""}
    badValues = {"partPicturePath": [1, None]}

    def test_picture(self):
        path = os.path.join(self.directory, "red.png")
        picture = QtTool.create_picture(10, 10, lambda painter, width, height: QtTool.draw_rectangle(painter, (0, 0, width, height), "#ff0000"))
        assert picture.save(path) == True

        icon = self.create(elementArea=[0, 0, 200, 100], partPicturePath=path)
        assert icon.get_picture_area() == (50, 0, 100, 100)
        drawing = self.draw_in_picture(lambda painter, width, height: icon.draw_part(painter), 200, 100)
        assert drawing.pixelColor(100, 50).name() == "#ff0000"
        assert drawing.pixelColor(20, 50).alpha() == 0

        # the file is read only one time
        os.remove(path)
        assert self.draw_in_picture(lambda painter, width, height: icon.draw_part(painter), 200, 100) == drawing

    def test_character(self):
        icon = self.create(elementArea=[0, 0, 200, 100], partText="A")
        assert icon.get_letter_size() == 75
        assert self.get_colors(self.draw_in_picture(lambda painter, width, height: icon.draw_part(painter), 200, 100)) != set()

    def test_vector_picture(self):
        icon = self.create(elementArea=[0, 0, 100, 100], partPicturePath=GraphicElement.get_icon_path("lock"), partColor="#ff0000")
        draw = lambda: self.get_colors(self.draw_in_picture(lambda painter, width, height: icon.draw_part(painter), 100, 100))
        assert "#ff0000" in str(draw())
        # the picture takes the new color
        icon.partColor = "#00ff00"
        assert "#00ff00" in str(draw())
