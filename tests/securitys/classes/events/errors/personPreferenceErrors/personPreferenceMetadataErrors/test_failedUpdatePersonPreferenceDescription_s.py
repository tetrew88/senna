"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceMetadataErrors.failedUpdatePersonPreferenceDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdatePersonPreferenceDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdatePersonPreferenceDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdatePersonPreferenceDescription
    target = PersonPreferenceTarget()
