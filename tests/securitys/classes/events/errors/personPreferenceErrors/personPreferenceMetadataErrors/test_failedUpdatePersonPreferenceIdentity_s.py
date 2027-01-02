"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceMetadataErrors.failedUpdatePersonPreferenceIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdatePersonPreferenceIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdatePersonPreferenceIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdatePersonPreferenceIdentity
    target = PersonPreferenceTarget()
