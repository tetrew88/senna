"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStateErrors.ramStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_ramStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RamStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RamStateError
    target = RamTarget()
