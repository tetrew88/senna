"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.inputs.buttons.iconButton import *
from tests.commons.commonElementTests_f import *

class Test_iconButton_f(CommonElementTests_f, unittest.TestCase):
    """
        functional testing class of the IconButton

            heritage:
                CommonElementTests_f
    """

    coreClass = IconButton
    values = {"buttonIcon": "A", "buttonPicturePath": "", "buttonIconColor": "good"}
