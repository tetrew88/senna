"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceStorageErrors.personPreferenceStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_personPreferenceStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonPreferenceStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonPreferenceStorageError
    target = PersonPreferenceTarget()
