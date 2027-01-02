"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceStateErrors.failedActivatePersonPreference import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivatePersonPreference_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivatePersonPreference

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivatePersonPreference
    target = PersonPreferenceTarget()
