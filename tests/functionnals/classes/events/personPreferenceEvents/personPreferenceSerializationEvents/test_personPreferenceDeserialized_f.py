"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceSerializationEvents.personPreferenceDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_personPreferenceDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonPreferenceDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonPreferenceDeserialized
    target = PersonPreferenceTarget()
