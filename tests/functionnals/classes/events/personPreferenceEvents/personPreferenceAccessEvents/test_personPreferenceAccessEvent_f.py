"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceAccessEvents.personPreferenceAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_personPreferenceAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonPreferenceAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonPreferenceAccessEvent
    target = PersonPreferenceTarget()
