"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceMetadataErrors.personPreferenceMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_personPreferenceMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonPreferenceMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonPreferenceMetadataError
    target = PersonPreferenceTarget()
