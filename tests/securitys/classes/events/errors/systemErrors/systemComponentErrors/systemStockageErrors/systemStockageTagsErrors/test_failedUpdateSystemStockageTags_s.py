"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageTagsErrors.failedUpdateSystemStockageTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateSystemStockageTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateSystemStockageTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateSystemStockageTags
    target = SystemStockageTarget()
