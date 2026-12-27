"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramAccessErrors.ramAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_ramAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RamAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RamAccessError
    target = RamTarget()
