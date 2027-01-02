"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceSerializationErrors.failedSerializePersonPreference import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializePersonPreference_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializePersonPreference

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializePersonPreference
    target = PersonPreferenceTarget()
