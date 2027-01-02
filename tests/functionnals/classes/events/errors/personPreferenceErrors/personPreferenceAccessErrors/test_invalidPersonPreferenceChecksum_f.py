"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceAccessErrors.invalidPersonPreferenceChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidPersonPreferenceChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidPersonPreferenceChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidPersonPreferenceChecksum
    target = PersonPreferenceTarget()
