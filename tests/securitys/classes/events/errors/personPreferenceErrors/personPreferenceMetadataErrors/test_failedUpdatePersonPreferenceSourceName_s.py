"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceMetadataErrors.failedUpdatePersonPreferenceSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdatePersonPreferenceSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdatePersonPreferenceSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdatePersonPreferenceSourceName
    target = PersonPreferenceTarget()
