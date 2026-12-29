"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.parts.textPart import *
from tests.commons.commonElementTests_s import *

class Test_textPart_s(CommonElementTests_s, unittest.TestCase):
    """
        security testing class of the TextPart

            heritage:
                CommonElementTests_s
    """

    coreClass = TextPart
    values = {"partText": "hello", "partSize": "title", "partFont": "title", "partAlignment": "right", "partIsBold": True}
