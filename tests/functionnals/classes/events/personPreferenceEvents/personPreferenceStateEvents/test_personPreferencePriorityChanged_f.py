"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceStateEvents.personPreferencePriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_personPreferencePriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonPreferencePriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonPreferencePriorityChanged
    target = PersonPreferenceTarget()
