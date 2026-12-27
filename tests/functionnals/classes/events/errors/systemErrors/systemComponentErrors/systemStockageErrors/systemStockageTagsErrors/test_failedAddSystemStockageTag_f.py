"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageTagsErrors.failedAddSystemStockageTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddSystemStockageTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddSystemStockageTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddSystemStockageTag
    target = SystemStockageTarget()
