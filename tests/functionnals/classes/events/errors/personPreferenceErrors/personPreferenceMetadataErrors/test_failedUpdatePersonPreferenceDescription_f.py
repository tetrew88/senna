"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceMetadataErrors.failedUpdatePersonPreferenceDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdatePersonPreferenceDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdatePersonPreferenceDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdatePersonPreferenceDescription
    target = PersonPreferenceTarget()
