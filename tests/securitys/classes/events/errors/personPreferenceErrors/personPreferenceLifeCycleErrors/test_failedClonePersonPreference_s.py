"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceLifeCycleErrors.failedClonePersonPreference import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedClonePersonPreference_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedClonePersonPreference

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedClonePersonPreference
    target = PersonPreferenceTarget()
