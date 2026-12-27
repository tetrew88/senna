"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramMetadataErrors.failedUpdateRamSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateRamSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateRamSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateRamSourceName
    target = RamTarget()
