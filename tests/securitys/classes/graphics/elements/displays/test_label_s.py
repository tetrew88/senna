"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.displays.label import *
from tests.commons.commonElementTests_s import *

class Test_label_s(CommonElementTests_s, unittest.TestCase):
    """
        security testing class of the Label

            heritage:
                CommonElementTests_s
    """

    coreClass = Label
    values = {"labelSize": "title", "labelColor": "accent", "labelAlignment": "center", "labelIsBold": True}
