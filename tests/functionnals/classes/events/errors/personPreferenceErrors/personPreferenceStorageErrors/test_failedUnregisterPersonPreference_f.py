"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceStorageErrors.failedUnregisterPersonPreference import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterPersonPreference_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterPersonPreference

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterPersonPreference
    target = PersonPreferenceTarget()
