"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personComparisonEvents.personComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_personComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonComparisonEvent
    target = PersonTarget()
