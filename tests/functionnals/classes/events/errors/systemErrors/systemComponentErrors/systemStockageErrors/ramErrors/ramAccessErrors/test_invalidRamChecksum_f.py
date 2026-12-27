"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramAccessErrors.invalidRamChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidRamChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidRamChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidRamChecksum
    target = RamTarget()
