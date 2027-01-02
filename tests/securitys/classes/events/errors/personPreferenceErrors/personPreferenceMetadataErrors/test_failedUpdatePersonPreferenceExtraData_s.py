"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceMetadataErrors.failedUpdatePersonPreferenceExtraData import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdatePersonPreferenceExtraData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdatePersonPreferenceExtraData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdatePersonPreferenceExtraData
    target = PersonPreferenceTarget()
