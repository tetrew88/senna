"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.parts.iconPart import *
from tests.commons.commonElementTests_s import *

class Test_iconPart_s(CommonElementTests_s, unittest.TestCase):
    """
        security testing class of the IconPart

            heritage:
                CommonElementTests_s

            test list (in addition to the inherited tests):
                bad picture
    """

    coreClass = IconPart
    values = {"partPicturePath": ""}

    def test_bad_picture(self):
        path = os.path.join(self.directory, "bad.png")

        with open(path, "wb") as file:
            file.write(b"not a picture")

        for badPath in [path, "unknown.png", self.directory]:
            icon = self.create(elementArea=[0, 0, 200, 100], partPicturePath=badPath)
            assert self.get_colors(self.draw_in_picture(lambda painter, width, height: icon.draw_part(painter), 200, 100)) == set()
