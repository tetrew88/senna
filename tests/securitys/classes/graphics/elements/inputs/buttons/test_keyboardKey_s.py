"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.inputs.buttons.keyboardKey import *
from tests.commons.commonElementTests_s import *

class Test_keyboardKey_s(CommonElementTests_s, unittest.TestCase):
    """
        security testing class of the KeyboardKey

            heritage:
                CommonElementTests_s
    """

    coreClass = KeyboardKey
    values = {"keyName": "a", "inputText": "a"}
