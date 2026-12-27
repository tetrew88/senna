"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageMetadataErrors.failedUpdateSystemStockageSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateSystemStockageSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateSystemStockageSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateSystemStockageSourceName
    target = SystemStockageTarget()
