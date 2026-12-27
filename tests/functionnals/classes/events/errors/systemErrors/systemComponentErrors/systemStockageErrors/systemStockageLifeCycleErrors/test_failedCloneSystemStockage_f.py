"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageLifeCycleErrors.failedCloneSystemStockage import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneSystemStockage_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneSystemStockage

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneSystemStockage
    target = SystemStockageTarget()
