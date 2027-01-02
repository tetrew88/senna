"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceStateErrors.personPreferenceReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_personPreferenceReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonPreferenceReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonPreferenceReadOnlyError
    target = PersonPreferenceTarget()
