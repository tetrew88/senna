"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStateErrors.ramUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_ramUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RamUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RamUnlockedError
    target = RamTarget()
