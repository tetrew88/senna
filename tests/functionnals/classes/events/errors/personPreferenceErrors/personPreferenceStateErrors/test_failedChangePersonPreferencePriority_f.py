"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceStateErrors.failedChangePersonPreferencePriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangePersonPreferencePriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangePersonPreferencePriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangePersonPreferencePriority
    target = PersonPreferenceTarget()
