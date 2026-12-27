"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramMetadataErrors.failedUpdateRamDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateRamDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateRamDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateRamDescription
    target = RamTarget()
