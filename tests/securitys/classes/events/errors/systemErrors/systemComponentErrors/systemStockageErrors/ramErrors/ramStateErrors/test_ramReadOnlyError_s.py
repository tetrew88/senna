"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStateErrors.ramReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_ramReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RamReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RamReadOnlyError
    target = RamTarget()
