"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceStateErrors.failedUnlockPersonPreference import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockPersonPreference_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockPersonPreference

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockPersonPreference
    target = PersonPreferenceTarget()
