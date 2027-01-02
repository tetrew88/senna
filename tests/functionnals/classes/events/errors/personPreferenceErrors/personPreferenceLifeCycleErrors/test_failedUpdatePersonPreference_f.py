"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceLifeCycleErrors.failedUpdatePersonPreference import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdatePersonPreference_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdatePersonPreference

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdatePersonPreference
    target = PersonPreferenceTarget()
