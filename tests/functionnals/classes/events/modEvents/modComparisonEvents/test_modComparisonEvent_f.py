"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modComparisonEvents.modComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_modComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModComparisonEvent
    target = ModTarget()
