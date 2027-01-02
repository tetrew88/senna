"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceStorageErrors.failedLoadPersonPreference import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadPersonPreference_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadPersonPreference

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadPersonPreference
    target = PersonPreferenceTarget()
