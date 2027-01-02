"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceSerializationEvents.personPreferenceSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_personPreferenceSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonPreferenceSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonPreferenceSerializationEvent
    target = PersonPreferenceTarget()
