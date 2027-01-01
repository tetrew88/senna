"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busComparisonEvents.busEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_busEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BusEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BusEqualityChecked
    target = BusTarget()
