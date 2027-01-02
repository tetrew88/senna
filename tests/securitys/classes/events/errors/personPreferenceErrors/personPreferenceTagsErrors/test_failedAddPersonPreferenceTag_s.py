"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceTagsErrors.failedAddPersonPreferenceTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddPersonPreferenceTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddPersonPreferenceTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddPersonPreferenceTag
    target = PersonPreferenceTarget()
