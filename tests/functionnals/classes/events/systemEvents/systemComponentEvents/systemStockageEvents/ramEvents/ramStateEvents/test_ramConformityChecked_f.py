"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStateEvents.ramConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_ramConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RamConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RamConformityChecked
    target = RamTarget()
