"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.inputs.windowCard import *
from tests.commons.commonElementTests_s import *

class Test_windowCard_s(CommonElementTests_s, unittest.TestCase):
    """
        security testing class of the WindowCard

            heritage:
                CommonElementTests_s
    """

    coreClass = WindowCard
