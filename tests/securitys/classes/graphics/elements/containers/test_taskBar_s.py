"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.containers.taskBar import *
from tests.commons.commonElementTests_s import *

class Test_taskBar_s(CommonElementTests_s, unittest.TestCase):
    """
        security testing class of the TaskBar

            heritage:
                CommonElementTests_s
    """

    coreClass = TaskBar
    values = {"barSide": "bottom", "barAlignment": "center"}
