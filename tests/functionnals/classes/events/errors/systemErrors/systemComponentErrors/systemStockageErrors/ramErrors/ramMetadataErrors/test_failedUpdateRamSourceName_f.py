"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramMetadataErrors.failedUpdateRamSourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateRamSourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateRamSourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateRamSourceName
    target = RamTarget()
