"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_personPreferenceAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonPreferenceAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonPreferenceAttributeNotConform
    target = PersonPreferenceTarget()
