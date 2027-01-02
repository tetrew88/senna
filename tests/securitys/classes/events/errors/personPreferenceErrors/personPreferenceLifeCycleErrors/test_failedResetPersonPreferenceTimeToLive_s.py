"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceLifeCycleErrors.failedResetPersonPreferenceTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetPersonPreferenceTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetPersonPreferenceTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetPersonPreferenceTimeToLive
    target = PersonPreferenceTarget()
