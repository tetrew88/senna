"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStateErrors.ramActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_ramActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RamActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RamActiveError
    target = RamTarget()
