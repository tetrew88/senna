"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.inputs.topPanelHandle import *
from tests.commons.commonElementTests_s import *

class Test_topPanelHandle_s(CommonElementTests_s, unittest.TestCase):
    """
        security testing class of the TopPanelHandle

            heritage:
                CommonElementTests_s
    """

    coreClass = TopPanelHandle
