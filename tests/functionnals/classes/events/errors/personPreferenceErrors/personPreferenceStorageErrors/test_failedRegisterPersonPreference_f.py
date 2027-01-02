"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceStorageErrors.failedRegisterPersonPreference import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterPersonPreference_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterPersonPreference

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterPersonPreference
    target = PersonPreferenceTarget()
