"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceComparisonEvents.personPreferenceDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_personPreferenceDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonPreferenceDiffChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonPreferenceDiffChecked
    target = PersonPreferenceTarget()
