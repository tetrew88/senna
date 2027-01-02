"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceStateErrors.personPreferenceInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_personPreferenceInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonPreferenceInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonPreferenceInactiveError
    target = PersonPreferenceTarget()
