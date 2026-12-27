"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramLifeCycleErrors.failedCreateRam import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateRam_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateRam

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateRam
    target = RamTarget()
