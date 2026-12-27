"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramTagsErrors.failedUpdateRamTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateRamTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateRamTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateRamTags
    target = RamTarget()
