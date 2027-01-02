"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceAccessErrors.failedCheckPersonPreferenceChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckPersonPreferenceChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckPersonPreferenceChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckPersonPreferenceChecksum
    target = PersonPreferenceTarget()
