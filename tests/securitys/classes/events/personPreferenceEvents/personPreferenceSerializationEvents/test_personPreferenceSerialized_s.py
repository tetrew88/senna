"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceSerializationEvents.personPreferenceSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_personPreferenceSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonPreferenceSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonPreferenceSerialized
    target = PersonPreferenceTarget()
