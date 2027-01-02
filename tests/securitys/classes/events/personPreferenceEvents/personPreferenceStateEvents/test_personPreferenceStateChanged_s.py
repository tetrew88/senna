"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceStateEvents.personPreferenceStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_personPreferenceStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonPreferenceStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonPreferenceStateChanged
    target = PersonPreferenceTarget()
