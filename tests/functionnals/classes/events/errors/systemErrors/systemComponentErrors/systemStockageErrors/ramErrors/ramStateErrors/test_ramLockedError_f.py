"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStateErrors.ramLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_ramLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RamLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RamLockedError
    target = RamTarget()
