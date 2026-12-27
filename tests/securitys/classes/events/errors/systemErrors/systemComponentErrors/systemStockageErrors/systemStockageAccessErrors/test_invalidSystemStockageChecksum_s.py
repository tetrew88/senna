"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageAccessErrors.invalidSystemStockageChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidSystemStockageChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidSystemStockageChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidSystemStockageChecksum
    target = SystemStockageTarget()
