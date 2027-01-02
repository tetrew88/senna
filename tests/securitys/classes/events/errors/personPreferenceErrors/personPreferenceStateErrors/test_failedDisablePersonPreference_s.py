"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceStateErrors.failedDisablePersonPreference import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisablePersonPreference_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisablePersonPreference

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisablePersonPreference
    target = PersonPreferenceTarget()
