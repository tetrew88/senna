"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceLifeCycleEvents.personPreferenceTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_personPreferenceTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonPreferenceTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonPreferenceTimeToLiveUpdated
    target = PersonPreferenceTarget()
