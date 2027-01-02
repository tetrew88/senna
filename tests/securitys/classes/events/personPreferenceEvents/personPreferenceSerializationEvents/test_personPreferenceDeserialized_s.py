"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceSerializationEvents.personPreferenceDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_personPreferenceDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonPreferenceDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonPreferenceDeserialized
    target = PersonPreferenceTarget()
