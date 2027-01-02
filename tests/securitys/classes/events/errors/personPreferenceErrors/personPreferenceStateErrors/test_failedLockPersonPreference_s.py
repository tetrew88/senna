"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceStateErrors.failedLockPersonPreference import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockPersonPreference_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockPersonPreference

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockPersonPreference
    target = PersonPreferenceTarget()
