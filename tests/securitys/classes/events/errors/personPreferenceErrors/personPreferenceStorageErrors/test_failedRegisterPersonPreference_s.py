"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceStorageErrors.failedRegisterPersonPreference import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterPersonPreference_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterPersonPreference

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterPersonPreference
    target = PersonPreferenceTarget()
