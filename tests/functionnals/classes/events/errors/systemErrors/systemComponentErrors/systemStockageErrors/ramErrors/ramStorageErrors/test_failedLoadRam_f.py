"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStorageErrors.failedLoadRam import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadRam_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadRam

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadRam
    target = RamTarget()
