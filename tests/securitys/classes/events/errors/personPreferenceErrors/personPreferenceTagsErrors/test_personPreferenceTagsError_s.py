"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceTagsErrors.personPreferenceTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_personPreferenceTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonPreferenceTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonPreferenceTagsError
    target = PersonPreferenceTarget()
