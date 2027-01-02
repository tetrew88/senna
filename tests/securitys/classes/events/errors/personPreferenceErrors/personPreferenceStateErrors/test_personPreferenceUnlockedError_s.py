"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceStateErrors.personPreferenceUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_personPreferenceUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonPreferenceUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonPreferenceUnlockedError
    target = PersonPreferenceTarget()
