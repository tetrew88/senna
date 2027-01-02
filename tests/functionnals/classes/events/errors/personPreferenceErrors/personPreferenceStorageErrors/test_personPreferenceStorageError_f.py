"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceStorageErrors.personPreferenceStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_personPreferenceStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonPreferenceStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonPreferenceStorageError
    target = PersonPreferenceTarget()
