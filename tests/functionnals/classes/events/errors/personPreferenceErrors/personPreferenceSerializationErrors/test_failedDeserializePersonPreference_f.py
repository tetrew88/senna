"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceSerializationErrors.failedDeserializePersonPreference import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializePersonPreference_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializePersonPreference

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializePersonPreference
    target = PersonPreferenceTarget()
