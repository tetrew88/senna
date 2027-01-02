"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceSerializationEvents.personPreferenceSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_personPreferenceSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonPreferenceSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonPreferenceSerializationEvent
    target = PersonPreferenceTarget()
