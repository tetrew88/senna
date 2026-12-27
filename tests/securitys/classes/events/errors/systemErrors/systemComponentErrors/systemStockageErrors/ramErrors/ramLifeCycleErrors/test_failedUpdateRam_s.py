"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramLifeCycleErrors.failedUpdateRam import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateRam_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateRam

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateRam
    target = RamTarget()
