"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramError import *
from tests.commons.commonTargetEventTests_s import *

class Test_ramError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RamError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RamError
    target = RamTarget()
