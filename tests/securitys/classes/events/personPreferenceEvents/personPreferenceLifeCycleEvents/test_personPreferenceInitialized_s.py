"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceLifeCycleEvents.personPreferenceInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_personPreferenceInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonPreferenceInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonPreferenceInitialized
    target = PersonPreferenceTarget()
