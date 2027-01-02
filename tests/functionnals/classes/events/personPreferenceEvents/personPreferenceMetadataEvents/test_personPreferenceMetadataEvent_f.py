"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceMetadataEvents.personPreferenceMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_personPreferenceMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonPreferenceMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonPreferenceMetadataEvent
    target = PersonPreferenceTarget()
