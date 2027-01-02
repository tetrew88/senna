"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_personPreferenceEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonPreferenceEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonPreferenceEvent
    target = PersonPreferenceTarget()
