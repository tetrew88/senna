"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStateEvents.ramUsageNormalized import *
from tests.commons.commonTargetEventTests_s import *

class Test_ramUsageNormalized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RamUsageNormalized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RamUsageNormalized
    target = RamTarget()
