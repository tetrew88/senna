"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceMetadataEvents.personPreferenceMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_personPreferenceMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonPreferenceMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonPreferenceMetadataEvent
    target = PersonPreferenceTarget()
