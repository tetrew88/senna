"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStateErrors.failedActivateRam import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateRam_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateRam

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateRam
    target = RamTarget()
