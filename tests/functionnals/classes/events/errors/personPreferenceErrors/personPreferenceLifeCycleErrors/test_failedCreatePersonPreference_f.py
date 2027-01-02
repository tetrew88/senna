"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceLifeCycleErrors.failedCreatePersonPreference import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreatePersonPreference_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreatePersonPreference

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreatePersonPreference
    target = PersonPreferenceTarget()
