"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStorageErrors.failedSaveRam import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveRam_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveRam

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveRam
    target = RamTarget()
