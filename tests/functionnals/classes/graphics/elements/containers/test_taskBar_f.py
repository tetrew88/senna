"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.containers.taskBar import *
from tests.commons.commonElementTests_f import *

class Test_taskBar_f(CommonElementTests_f, unittest.TestCase):
    """
        functional testing class of the TaskBar

            heritage:
                CommonElementTests_f
    """

    coreClass = TaskBar
    values = {"barSide": "bottom", "barAlignment": "center"}
