"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceComparisonEvents.personPreferenceComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_personPreferenceComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonPreferenceComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonPreferenceComparisonEvent
    target = PersonPreferenceTarget()
