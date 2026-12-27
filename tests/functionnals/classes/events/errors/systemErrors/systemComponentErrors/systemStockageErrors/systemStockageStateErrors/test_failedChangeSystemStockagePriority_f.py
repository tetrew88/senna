"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.failedChangeSystemStockagePriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeSystemStockagePriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeSystemStockagePriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeSystemStockagePriority
    target = SystemStockageTarget()
