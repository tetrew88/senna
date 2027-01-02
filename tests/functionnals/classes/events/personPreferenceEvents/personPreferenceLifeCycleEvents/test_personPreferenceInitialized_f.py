"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceLifeCycleEvents.personPreferenceInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_personPreferenceInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonPreferenceInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonPreferenceInitialized
    target = PersonPreferenceTarget()
