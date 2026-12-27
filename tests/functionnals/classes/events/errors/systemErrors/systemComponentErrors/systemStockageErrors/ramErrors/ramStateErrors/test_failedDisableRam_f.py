"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStateErrors.failedDisableRam import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableRam_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableRam

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableRam
    target = RamTarget()
