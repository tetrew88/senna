"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStateErrors.ramStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_ramStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RamStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RamStateError
    target = RamTarget()
