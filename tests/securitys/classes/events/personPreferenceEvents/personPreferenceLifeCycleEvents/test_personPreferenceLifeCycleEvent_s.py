"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceLifeCycleEvents.personPreferenceLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_personPreferenceLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonPreferenceLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonPreferenceLifeCycleEvent
    target = PersonPreferenceTarget()
