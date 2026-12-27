"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStateErrors.ramUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_ramUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RamUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RamUnlockedError
    target = RamTarget()
