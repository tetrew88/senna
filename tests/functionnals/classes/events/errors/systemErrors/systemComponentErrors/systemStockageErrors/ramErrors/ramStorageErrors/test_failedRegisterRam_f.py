"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStorageErrors.failedRegisterRam import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterRam_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterRam

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterRam
    target = RamTarget()
