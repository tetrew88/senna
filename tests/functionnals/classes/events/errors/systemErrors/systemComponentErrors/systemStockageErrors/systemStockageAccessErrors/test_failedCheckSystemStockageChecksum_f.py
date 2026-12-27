"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageAccessErrors.failedCheckSystemStockageChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckSystemStockageChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckSystemStockageChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckSystemStockageChecksum
    target = SystemStockageTarget()
