"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageMetadataErrors.failedUpdateSystemStockageExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateSystemStockageExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateSystemStockageExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateSystemStockageExtraData
    target = SystemStockageTarget()
