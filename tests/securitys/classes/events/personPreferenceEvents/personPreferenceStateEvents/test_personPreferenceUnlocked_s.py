"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceStateEvents.personPreferenceUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_personPreferenceUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonPreferenceUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonPreferenceUnlocked
    target = PersonPreferenceTarget()
