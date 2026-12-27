"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramLifeCycleErrors.failedInitializeRam import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeRam_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeRam

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeRam
    target = RamTarget()
