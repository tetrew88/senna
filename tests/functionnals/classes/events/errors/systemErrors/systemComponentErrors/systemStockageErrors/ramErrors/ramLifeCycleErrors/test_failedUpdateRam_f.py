"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramLifeCycleErrors.failedUpdateRam import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateRam_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateRam

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateRam
    target = RamTarget()
