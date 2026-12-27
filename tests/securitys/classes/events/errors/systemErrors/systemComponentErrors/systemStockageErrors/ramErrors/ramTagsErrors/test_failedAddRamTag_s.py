"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramTagsErrors.failedAddRamTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddRamTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddRamTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddRamTag
    target = RamTarget()
