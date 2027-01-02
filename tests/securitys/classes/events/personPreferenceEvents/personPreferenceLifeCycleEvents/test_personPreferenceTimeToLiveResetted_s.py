"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceLifeCycleEvents.personPreferenceTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_personPreferenceTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonPreferenceTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonPreferenceTimeToLiveResetted
    target = PersonPreferenceTarget()
