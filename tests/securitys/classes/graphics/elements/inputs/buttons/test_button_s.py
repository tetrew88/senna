"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.inputs.buttons.button import *
from tests.commons.commonElementTests_s import *

class Test_button_s(CommonElementTests_s, unittest.TestCase):
    """
        security testing class of the Button

            heritage:
                CommonElementTests_s
    """

    coreClass = Button
    values = {"buttonIsMain": True}
