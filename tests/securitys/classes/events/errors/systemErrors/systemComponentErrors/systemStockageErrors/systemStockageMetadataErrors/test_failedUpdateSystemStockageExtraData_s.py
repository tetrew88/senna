"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageMetadataErrors.failedUpdateSystemStockageExtraData import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateSystemStockageExtraData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateSystemStockageExtraData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateSystemStockageExtraData
    target = SystemStockageTarget()
