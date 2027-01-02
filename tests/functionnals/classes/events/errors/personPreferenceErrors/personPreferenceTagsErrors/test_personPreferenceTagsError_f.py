"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceTagsErrors.personPreferenceTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_personPreferenceTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonPreferenceTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonPreferenceTagsError
    target = PersonPreferenceTarget()
