"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceLifeCycleEvents.personPreferenceCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_personPreferenceCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonPreferenceCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonPreferenceCloned
    target = PersonPreferenceTarget()
