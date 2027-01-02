"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceTagsErrors.failedRemovePersonPreferenceTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemovePersonPreferenceTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemovePersonPreferenceTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemovePersonPreferenceTag
    target = PersonPreferenceTarget()
