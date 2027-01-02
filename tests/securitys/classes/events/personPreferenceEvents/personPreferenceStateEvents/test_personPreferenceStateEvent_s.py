"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceStateEvents.personPreferenceStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_personPreferenceStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonPreferenceStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonPreferenceStateEvent
    target = PersonPreferenceTarget()
