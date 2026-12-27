"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageMetadataErrors.failedUpdateSystemStockageSourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateSystemStockageSourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateSystemStockageSourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateSystemStockageSourceName
    target = SystemStockageTarget()
