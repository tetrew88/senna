"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceLifeCycleErrors.failedUpdatePersonPreference import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdatePersonPreference_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdatePersonPreference

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdatePersonPreference
    target = PersonPreferenceTarget()
