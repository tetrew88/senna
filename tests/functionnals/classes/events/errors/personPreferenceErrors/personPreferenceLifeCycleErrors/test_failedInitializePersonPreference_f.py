"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceLifeCycleErrors.failedInitializePersonPreference import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializePersonPreference_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializePersonPreference

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializePersonPreference
    target = PersonPreferenceTarget()
