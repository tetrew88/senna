"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busComparisonEvents.busComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_busComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BusComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BusComparisonEvent
    target = BusTarget()
