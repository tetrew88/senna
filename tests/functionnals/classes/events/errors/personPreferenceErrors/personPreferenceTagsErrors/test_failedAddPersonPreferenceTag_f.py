"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceTagsErrors.failedAddPersonPreferenceTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddPersonPreferenceTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddPersonPreferenceTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddPersonPreferenceTag
    target = PersonPreferenceTarget()
