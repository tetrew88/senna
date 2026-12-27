"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComparisonEvents.systemComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemComparisonEvent
    target = SystemTarget()
