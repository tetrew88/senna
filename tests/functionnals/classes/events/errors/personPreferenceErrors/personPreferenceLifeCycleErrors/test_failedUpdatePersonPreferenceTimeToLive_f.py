"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceLifeCycleErrors.failedUpdatePersonPreferenceTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdatePersonPreferenceTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdatePersonPreferenceTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdatePersonPreferenceTimeToLive
    target = PersonPreferenceTarget()
