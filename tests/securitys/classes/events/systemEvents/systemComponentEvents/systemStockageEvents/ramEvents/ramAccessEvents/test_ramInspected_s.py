"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramAccessEvents.ramInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_ramInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RamInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RamInspected
    target = RamTarget()
