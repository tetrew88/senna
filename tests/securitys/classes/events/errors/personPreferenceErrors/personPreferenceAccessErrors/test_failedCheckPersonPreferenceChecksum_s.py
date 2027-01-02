"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceAccessErrors.failedCheckPersonPreferenceChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckPersonPreferenceChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckPersonPreferenceChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckPersonPreferenceChecksum
    target = PersonPreferenceTarget()
