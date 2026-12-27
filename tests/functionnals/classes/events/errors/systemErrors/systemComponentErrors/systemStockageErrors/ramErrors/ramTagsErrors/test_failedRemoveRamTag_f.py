"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramTagsErrors.failedRemoveRamTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveRamTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveRamTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveRamTag
    target = RamTarget()
