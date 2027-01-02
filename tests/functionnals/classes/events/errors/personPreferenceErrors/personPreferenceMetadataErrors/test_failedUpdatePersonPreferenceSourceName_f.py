"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceMetadataErrors.failedUpdatePersonPreferenceSourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdatePersonPreferenceSourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdatePersonPreferenceSourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdatePersonPreferenceSourceName
    target = PersonPreferenceTarget()
