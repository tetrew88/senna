"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceSerializationErrors.personPreferenceSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_personPreferenceSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonPreferenceSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonPreferenceSerializationError
    target = PersonPreferenceTarget()
