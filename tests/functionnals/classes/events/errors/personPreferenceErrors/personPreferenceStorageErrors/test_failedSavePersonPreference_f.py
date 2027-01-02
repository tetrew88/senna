"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceStorageErrors.failedSavePersonPreference import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSavePersonPreference_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSavePersonPreference

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSavePersonPreference
    target = PersonPreferenceTarget()
