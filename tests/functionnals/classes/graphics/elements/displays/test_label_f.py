"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.displays.label import *
from tests.commons.commonElementTests_f import *

class Test_label_f(CommonElementTests_f, unittest.TestCase):
    """
        functional testing class of the Label

            heritage:
                CommonElementTests_f
    """

    coreClass = Label
    values = {"labelSize": "title", "labelColor": "accent", "labelAlignment": "center", "labelIsBold": True}
