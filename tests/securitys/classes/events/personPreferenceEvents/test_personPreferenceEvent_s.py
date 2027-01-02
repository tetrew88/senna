"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_personPreferenceEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonPreferenceEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonPreferenceEvent
    target = PersonPreferenceTarget()
