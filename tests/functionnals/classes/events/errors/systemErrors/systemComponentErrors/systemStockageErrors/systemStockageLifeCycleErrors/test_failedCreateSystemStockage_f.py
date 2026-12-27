"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageLifeCycleErrors.failedCreateSystemStockage import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateSystemStockage_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateSystemStockage

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateSystemStockage
    target = SystemStockageTarget()
