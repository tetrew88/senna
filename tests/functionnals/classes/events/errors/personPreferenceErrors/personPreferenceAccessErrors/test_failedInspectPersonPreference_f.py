"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceAccessErrors.failedInspectPersonPreference import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectPersonPreference_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectPersonPreference

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectPersonPreference
    target = PersonPreferenceTarget()
