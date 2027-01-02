"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceAccessErrors.failedInspectPersonPreference import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectPersonPreference_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectPersonPreference

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectPersonPreference
    target = PersonPreferenceTarget()
