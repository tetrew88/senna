"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.parts.textPart import *
from tests.commons.commonElementTests_f import *

class Test_textPart_f(CommonElementTests_f, unittest.TestCase):
    """
        functional testing class of the TextPart

            heritage:
                CommonElementTests_f
    """

    coreClass = TextPart
    values = {"partText": "hello", "partSize": "title", "partFont": "title", "partAlignment": "right", "partIsBold": True}
