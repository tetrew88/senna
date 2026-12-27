"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageLifeCycleErrors.failedInitializeSystemStockage import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeSystemStockage_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeSystemStockage

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeSystemStockage
    target = SystemStockageTarget()
