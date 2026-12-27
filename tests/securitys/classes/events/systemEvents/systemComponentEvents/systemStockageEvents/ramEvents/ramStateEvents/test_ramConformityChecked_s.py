"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStateEvents.ramConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_ramConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RamConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RamConformityChecked
    target = RamTarget()
