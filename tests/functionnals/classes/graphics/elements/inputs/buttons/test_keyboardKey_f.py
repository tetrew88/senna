"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.inputs.buttons.keyboardKey import *
from tests.commons.commonElementTests_f import *

class Test_keyboardKey_f(CommonElementTests_f, unittest.TestCase):
    """
        functional testing class of the KeyboardKey

            heritage:
                CommonElementTests_f
    """

    coreClass = KeyboardKey
    values = {"keyName": "a", "inputText": "a"}
