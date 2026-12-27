"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramComparisonEvents.ramComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_ramComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RamComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RamComparisonEvent
    target = RamTarget()
