"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceStateEvents.personPreferenceUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_personPreferenceUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonPreferenceUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonPreferenceUnlocked
    target = PersonPreferenceTarget()
