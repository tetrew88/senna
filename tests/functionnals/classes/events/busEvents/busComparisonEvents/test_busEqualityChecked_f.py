"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busComparisonEvents.busEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_busEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BusEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BusEqualityChecked
    target = BusTarget()
