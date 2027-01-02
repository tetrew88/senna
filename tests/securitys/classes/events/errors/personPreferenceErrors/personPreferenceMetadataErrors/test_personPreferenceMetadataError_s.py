"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceMetadataErrors.personPreferenceMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_personPreferenceMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonPreferenceMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonPreferenceMetadataError
    target = PersonPreferenceTarget()
