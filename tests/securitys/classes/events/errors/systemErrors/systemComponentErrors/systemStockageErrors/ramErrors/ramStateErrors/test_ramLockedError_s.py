"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStateErrors.ramLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_ramLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RamLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RamLockedError
    target = RamTarget()
