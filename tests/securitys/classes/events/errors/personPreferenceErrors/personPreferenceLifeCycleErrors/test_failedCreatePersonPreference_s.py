"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceLifeCycleErrors.failedCreatePersonPreference import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreatePersonPreference_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreatePersonPreference

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreatePersonPreference
    target = PersonPreferenceTarget()
