"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramLifeCycleErrors.failedCloneRam import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneRam_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneRam

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneRam
    target = RamTarget()
