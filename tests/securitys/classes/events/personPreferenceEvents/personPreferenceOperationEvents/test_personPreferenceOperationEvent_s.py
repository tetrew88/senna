"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceOperationEvents.personPreferenceOperationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_personPreferenceOperationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonPreferenceOperationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonPreferenceOperationEvent
    target = PersonPreferenceTarget()
