"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramLifeCycleErrors.failedRefreshRam import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRefreshRam_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRefreshRam

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRefreshRam
    target = RamTarget()
