"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceStateErrors.failedCheckPersonPreferenceConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckPersonPreferenceConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckPersonPreferenceConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckPersonPreferenceConformity
    target = PersonPreferenceTarget()
