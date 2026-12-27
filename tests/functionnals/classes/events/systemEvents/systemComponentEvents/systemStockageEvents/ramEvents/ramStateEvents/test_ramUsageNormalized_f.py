"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStateEvents.ramUsageNormalized import *
from tests.commons.commonTargetEventTests_f import *

class Test_ramUsageNormalized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RamUsageNormalized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RamUsageNormalized
    target = RamTarget()
