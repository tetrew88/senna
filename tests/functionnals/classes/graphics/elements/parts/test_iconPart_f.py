"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.parts.iconPart import *
from tests.commons.commonElementTests_f import *

class Test_iconPart_f(CommonElementTests_f, unittest.TestCase):
    """
        functional testing class of the IconPart

            heritage:
                CommonElementTests_f
    """

    coreClass = IconPart
    values = {"partPicturePath": ""}
