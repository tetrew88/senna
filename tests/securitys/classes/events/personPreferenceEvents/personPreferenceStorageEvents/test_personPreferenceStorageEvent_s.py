"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceStorageEvents.personPreferenceStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_personPreferenceStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonPreferenceStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonPreferenceStorageEvent
    target = PersonPreferenceTarget()
