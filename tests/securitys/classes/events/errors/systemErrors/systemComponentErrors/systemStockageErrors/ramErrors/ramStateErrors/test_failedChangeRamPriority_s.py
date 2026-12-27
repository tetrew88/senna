"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStateErrors.failedChangeRamPriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeRamPriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeRamPriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeRamPriority
    target = RamTarget()
