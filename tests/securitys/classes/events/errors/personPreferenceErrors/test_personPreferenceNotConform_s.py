"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_personPreferenceNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonPreferenceNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonPreferenceNotConform
    target = PersonPreferenceTarget()
