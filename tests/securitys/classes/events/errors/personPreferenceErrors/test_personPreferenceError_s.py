"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceError import *
from tests.commons.commonTargetEventTests_s import *

class Test_personPreferenceError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonPreferenceError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonPreferenceError
    target = PersonPreferenceTarget()
