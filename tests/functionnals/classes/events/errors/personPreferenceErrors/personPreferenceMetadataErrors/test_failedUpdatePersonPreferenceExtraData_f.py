"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceMetadataErrors.failedUpdatePersonPreferenceExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdatePersonPreferenceExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdatePersonPreferenceExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdatePersonPreferenceExtraData
    target = PersonPreferenceTarget()
