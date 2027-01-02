"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceLifeCycleErrors.failedInitializePersonPreference import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializePersonPreference_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializePersonPreference

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializePersonPreference
    target = PersonPreferenceTarget()
