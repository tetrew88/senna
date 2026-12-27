"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStateErrors.ramInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_ramInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RamInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RamInactiveError
    target = RamTarget()
