"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceStateErrors.failedLockPersonPreference import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockPersonPreference_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockPersonPreference

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockPersonPreference
    target = PersonPreferenceTarget()
