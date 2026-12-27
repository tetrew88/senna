"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStateErrors.failedChangeRamState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeRamState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeRamState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeRamState
    target = RamTarget()
