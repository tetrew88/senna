"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceOperationErrors.personPreferenceOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_personPreferenceOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonPreferenceOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonPreferenceOperationError
    target = PersonPreferenceTarget()
