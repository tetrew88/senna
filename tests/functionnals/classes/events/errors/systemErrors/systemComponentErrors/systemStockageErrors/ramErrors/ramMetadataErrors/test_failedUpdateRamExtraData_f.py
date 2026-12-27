"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramMetadataErrors.failedUpdateRamExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateRamExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateRamExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateRamExtraData
    target = RamTarget()
