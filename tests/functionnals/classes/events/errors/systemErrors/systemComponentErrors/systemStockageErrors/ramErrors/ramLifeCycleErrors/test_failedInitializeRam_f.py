"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramLifeCycleErrors.failedInitializeRam import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeRam_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeRam

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeRam
    target = RamTarget()
