"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramAccessEvents.ramInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_ramInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RamInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RamInspected
    target = RamTarget()
