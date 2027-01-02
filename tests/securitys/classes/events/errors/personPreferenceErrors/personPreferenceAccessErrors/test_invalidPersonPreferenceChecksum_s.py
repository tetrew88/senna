"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceAccessErrors.invalidPersonPreferenceChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidPersonPreferenceChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidPersonPreferenceChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidPersonPreferenceChecksum
    target = PersonPreferenceTarget()
