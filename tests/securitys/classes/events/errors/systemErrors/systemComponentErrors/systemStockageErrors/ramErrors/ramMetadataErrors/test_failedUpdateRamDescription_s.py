"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramMetadataErrors.failedUpdateRamDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateRamDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateRamDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateRamDescription
    target = RamTarget()
