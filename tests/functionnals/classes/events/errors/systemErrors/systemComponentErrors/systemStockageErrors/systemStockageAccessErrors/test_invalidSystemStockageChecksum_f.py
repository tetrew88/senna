"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageAccessErrors.invalidSystemStockageChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidSystemStockageChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidSystemStockageChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidSystemStockageChecksum
    target = SystemStockageTarget()
