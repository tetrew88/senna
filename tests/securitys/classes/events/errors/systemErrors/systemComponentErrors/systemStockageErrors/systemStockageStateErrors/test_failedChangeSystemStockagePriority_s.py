"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.failedChangeSystemStockagePriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeSystemStockagePriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeSystemStockagePriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeSystemStockagePriority
    target = SystemStockageTarget()
