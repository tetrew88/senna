"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceAccessErrors.personPreferenceAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_personPreferenceAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonPreferenceAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonPreferenceAccessError
    target = PersonPreferenceTarget()
