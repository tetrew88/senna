"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramTagsErrors.failedAddRamTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddRamTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddRamTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddRamTag
    target = RamTarget()
