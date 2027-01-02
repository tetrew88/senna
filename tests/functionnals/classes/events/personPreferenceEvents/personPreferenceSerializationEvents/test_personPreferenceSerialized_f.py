"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceSerializationEvents.personPreferenceSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_personPreferenceSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonPreferenceSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonPreferenceSerialized
    target = PersonPreferenceTarget()
