"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_personPreferenceAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonPreferenceAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonPreferenceAttributeNotConform
    target = PersonPreferenceTarget()
