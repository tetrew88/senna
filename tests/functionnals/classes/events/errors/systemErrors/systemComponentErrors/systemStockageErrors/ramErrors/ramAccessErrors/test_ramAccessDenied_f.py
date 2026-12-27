"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramAccessErrors.ramAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_ramAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RamAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RamAccessDenied
    target = RamTarget()
