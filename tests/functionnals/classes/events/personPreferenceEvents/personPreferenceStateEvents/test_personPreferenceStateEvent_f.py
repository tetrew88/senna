"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceStateEvents.personPreferenceStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_personPreferenceStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonPreferenceStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonPreferenceStateEvent
    target = PersonPreferenceTarget()
