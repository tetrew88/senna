"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceAccessErrors.personPreferenceAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_personPreferenceAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonPreferenceAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonPreferenceAccessDenied
    target = PersonPreferenceTarget()
