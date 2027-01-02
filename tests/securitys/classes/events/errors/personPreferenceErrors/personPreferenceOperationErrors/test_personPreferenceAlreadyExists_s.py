"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceOperationErrors.personPreferenceAlreadyExists import *
from tests.commons.commonTargetEventTests_s import *

class Test_personPreferenceAlreadyExists_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonPreferenceAlreadyExists

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonPreferenceAlreadyExists
    target = PersonPreferenceTarget()
