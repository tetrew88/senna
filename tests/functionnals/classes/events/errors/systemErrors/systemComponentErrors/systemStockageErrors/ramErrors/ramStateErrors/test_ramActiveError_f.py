"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStateErrors.ramActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_ramActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RamActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RamActiveError
    target = RamTarget()
