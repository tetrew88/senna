"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStateErrors.ramPriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_ramPriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RamPriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RamPriorityError
    target = RamTarget()
