"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceOperationErrors.personPreferenceNotFound import *
from tests.commons.commonTargetEventTests_s import *

class Test_personPreferenceNotFound_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonPreferenceNotFound

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonPreferenceNotFound
    target = PersonPreferenceTarget()
