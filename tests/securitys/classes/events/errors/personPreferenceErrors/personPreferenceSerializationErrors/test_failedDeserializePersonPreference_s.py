"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceSerializationErrors.failedDeserializePersonPreference import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializePersonPreference_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializePersonPreference

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializePersonPreference
    target = PersonPreferenceTarget()
