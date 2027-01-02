"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceLifeCycleErrors.failedResetPersonPreferenceTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetPersonPreferenceTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetPersonPreferenceTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetPersonPreferenceTimeToLive
    target = PersonPreferenceTarget()
