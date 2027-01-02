"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceLifeCycleEvents.personPreferenceTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_personPreferenceTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonPreferenceTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonPreferenceTimeToLiveUpdated
    target = PersonPreferenceTarget()
