"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceSerializationErrors.failedSerializePersonPreference import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializePersonPreference_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializePersonPreference

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializePersonPreference
    target = PersonPreferenceTarget()
