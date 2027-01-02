"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceComparisonEvents.personPreferenceComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_personPreferenceComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonPreferenceComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonPreferenceComparisonEvent
    target = PersonPreferenceTarget()
