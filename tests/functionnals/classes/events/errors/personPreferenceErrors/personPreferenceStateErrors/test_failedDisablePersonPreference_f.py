"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceStateErrors.failedDisablePersonPreference import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisablePersonPreference_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisablePersonPreference

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisablePersonPreference
    target = PersonPreferenceTarget()
