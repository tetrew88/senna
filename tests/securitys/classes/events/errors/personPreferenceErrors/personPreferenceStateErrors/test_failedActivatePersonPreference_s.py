"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceStateErrors.failedActivatePersonPreference import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivatePersonPreference_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivatePersonPreference

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivatePersonPreference
    target = PersonPreferenceTarget()
