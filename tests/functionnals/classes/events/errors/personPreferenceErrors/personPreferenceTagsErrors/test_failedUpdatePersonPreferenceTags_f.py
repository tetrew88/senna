"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceTagsErrors.failedUpdatePersonPreferenceTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdatePersonPreferenceTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdatePersonPreferenceTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdatePersonPreferenceTags
    target = PersonPreferenceTarget()
