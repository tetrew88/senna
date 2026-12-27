"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStateErrors.failedChangeRamState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeRamState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeRamState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeRamState
    target = RamTarget()
