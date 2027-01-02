"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceStateErrors.personPreferenceLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_personPreferenceLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonPreferenceLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonPreferenceLockedError
    target = PersonPreferenceTarget()
