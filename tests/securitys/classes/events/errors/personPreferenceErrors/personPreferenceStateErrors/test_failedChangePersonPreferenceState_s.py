"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceStateErrors.failedChangePersonPreferenceState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangePersonPreferenceState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangePersonPreferenceState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangePersonPreferenceState
    target = PersonPreferenceTarget()
