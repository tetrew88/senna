"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStateErrors.ramFullError import *
from tests.commons.commonTargetEventTests_f import *

class Test_ramFullError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RamFullError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RamFullError
    target = RamTarget()
