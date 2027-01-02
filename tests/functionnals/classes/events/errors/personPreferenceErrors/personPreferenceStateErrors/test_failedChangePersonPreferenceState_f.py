"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceStateErrors.failedChangePersonPreferenceState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangePersonPreferenceState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangePersonPreferenceState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangePersonPreferenceState
    target = PersonPreferenceTarget()
