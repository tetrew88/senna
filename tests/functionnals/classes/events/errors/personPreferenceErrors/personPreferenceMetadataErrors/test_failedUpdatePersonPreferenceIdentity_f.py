"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceMetadataErrors.failedUpdatePersonPreferenceIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdatePersonPreferenceIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdatePersonPreferenceIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdatePersonPreferenceIdentity
    target = PersonPreferenceTarget()
