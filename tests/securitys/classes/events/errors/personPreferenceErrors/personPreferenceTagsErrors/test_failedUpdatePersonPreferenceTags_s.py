"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceTagsErrors.failedUpdatePersonPreferenceTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdatePersonPreferenceTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdatePersonPreferenceTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdatePersonPreferenceTags
    target = PersonPreferenceTarget()
