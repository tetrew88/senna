"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceStateEvents.personPreferencePriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_personPreferencePriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonPreferencePriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonPreferencePriorityChanged
    target = PersonPreferenceTarget()
