"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceStorageErrors.failedSavePersonPreference import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSavePersonPreference_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSavePersonPreference

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSavePersonPreference
    target = PersonPreferenceTarget()
