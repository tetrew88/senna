"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStateErrors.ramFullError import *
from tests.commons.commonTargetEventTests_s import *

class Test_ramFullError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RamFullError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RamFullError
    target = RamTarget()
