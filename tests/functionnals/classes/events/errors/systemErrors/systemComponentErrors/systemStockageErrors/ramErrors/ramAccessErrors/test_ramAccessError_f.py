"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramAccessErrors.ramAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_ramAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RamAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RamAccessError
    target = RamTarget()
