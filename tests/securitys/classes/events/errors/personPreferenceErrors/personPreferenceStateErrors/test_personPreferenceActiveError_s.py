"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceStateErrors.personPreferenceActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_personPreferenceActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonPreferenceActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonPreferenceActiveError
    target = PersonPreferenceTarget()
