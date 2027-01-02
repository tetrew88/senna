"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceStorageErrors.failedUnregisterPersonPreference import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterPersonPreference_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterPersonPreference

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterPersonPreference
    target = PersonPreferenceTarget()
