"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.inputs.buttons.iconButton import *
from tests.commons.commonElementTests_s import *

class Test_iconButton_s(CommonElementTests_s, unittest.TestCase):
    """
        security testing class of the IconButton

            heritage:
                CommonElementTests_s
    """

    coreClass = IconButton
    values = {"buttonIcon": "A", "buttonPicturePath": "", "buttonIconColor": "good"}
