"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceComparisonEvents.personPreferenceDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_personPreferenceDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonPreferenceDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonPreferenceDiffChecked
    target = PersonPreferenceTarget()
