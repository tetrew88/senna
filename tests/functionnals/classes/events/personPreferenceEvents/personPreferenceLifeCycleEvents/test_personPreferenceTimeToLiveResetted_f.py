"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceLifeCycleEvents.personPreferenceTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_personPreferenceTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonPreferenceTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonPreferenceTimeToLiveResetted
    target = PersonPreferenceTarget()
