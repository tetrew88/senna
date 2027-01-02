"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceLifeCycleEvents.personPreferenceLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_personPreferenceLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonPreferenceLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonPreferenceLifeCycleEvent
    target = PersonPreferenceTarget()
