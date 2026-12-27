"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageAccessErrors.failedCheckSystemStockageChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckSystemStockageChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckSystemStockageChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckSystemStockageChecksum
    target = SystemStockageTarget()
