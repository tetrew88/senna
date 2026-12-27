"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageTagsErrors.failedUpdateSystemStockageTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateSystemStockageTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateSystemStockageTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateSystemStockageTags
    target = SystemStockageTarget()
