"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busComparisonEvents.busDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_busDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BusDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BusDiffChecked
    target = BusTarget()
