"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramTagsErrors.failedRemoveRamTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveRamTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveRamTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveRamTag
    target = RamTarget()
