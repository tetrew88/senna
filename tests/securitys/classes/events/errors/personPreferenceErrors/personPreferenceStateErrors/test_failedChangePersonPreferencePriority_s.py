"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceStateErrors.failedChangePersonPreferencePriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangePersonPreferencePriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangePersonPreferencePriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangePersonPreferencePriority
    target = PersonPreferenceTarget()
