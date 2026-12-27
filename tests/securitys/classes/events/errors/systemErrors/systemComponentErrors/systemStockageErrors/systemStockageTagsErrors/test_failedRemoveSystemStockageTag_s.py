"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageTagsErrors.failedRemoveSystemStockageTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveSystemStockageTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveSystemStockageTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveSystemStockageTag
    target = SystemStockageTarget()
