"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStateErrors.ramReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_ramReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RamReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RamReadOnlyError
    target = RamTarget()
