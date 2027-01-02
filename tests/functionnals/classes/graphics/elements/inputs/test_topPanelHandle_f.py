"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.inputs.topPanelHandle import *
from tests.commons.commonElementTests_f import *

class Test_topPanelHandle_f(CommonElementTests_f, unittest.TestCase):
    """
        functional testing class of the TopPanelHandle

            heritage:
                CommonElementTests_f
    """

    coreClass = TopPanelHandle
