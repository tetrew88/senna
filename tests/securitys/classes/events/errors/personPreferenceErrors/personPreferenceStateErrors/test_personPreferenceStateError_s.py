"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceStateErrors.personPreferenceStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_personPreferenceStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonPreferenceStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonPreferenceStateError
    target = PersonPreferenceTarget()
