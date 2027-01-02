"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceStorageErrors.failedLoadPersonPreference import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadPersonPreference_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadPersonPreference

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadPersonPreference
    target = PersonPreferenceTarget()
