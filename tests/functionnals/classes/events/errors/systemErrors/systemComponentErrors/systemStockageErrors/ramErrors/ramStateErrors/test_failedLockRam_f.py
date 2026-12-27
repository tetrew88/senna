"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStateErrors.failedLockRam import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockRam_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockRam

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockRam
    target = RamTarget()
