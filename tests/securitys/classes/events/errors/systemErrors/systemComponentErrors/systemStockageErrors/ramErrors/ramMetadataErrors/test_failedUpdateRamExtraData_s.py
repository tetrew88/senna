"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramMetadataErrors.failedUpdateRamExtraData import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateRamExtraData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateRamExtraData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateRamExtraData
    target = RamTarget()
