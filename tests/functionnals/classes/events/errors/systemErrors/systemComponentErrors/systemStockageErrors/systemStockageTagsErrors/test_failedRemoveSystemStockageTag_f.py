"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageTagsErrors.failedRemoveSystemStockageTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveSystemStockageTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveSystemStockageTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveSystemStockageTag
    target = SystemStockageTarget()
