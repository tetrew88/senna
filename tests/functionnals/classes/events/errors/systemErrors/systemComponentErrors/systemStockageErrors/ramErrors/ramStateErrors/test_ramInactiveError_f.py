"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStateErrors.ramInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_ramInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RamInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RamInactiveError
    target = RamTarget()
