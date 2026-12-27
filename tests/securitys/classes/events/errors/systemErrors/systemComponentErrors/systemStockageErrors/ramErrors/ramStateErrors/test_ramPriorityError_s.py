"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStateErrors.ramPriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_ramPriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RamPriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RamPriorityError
    target = RamTarget()
