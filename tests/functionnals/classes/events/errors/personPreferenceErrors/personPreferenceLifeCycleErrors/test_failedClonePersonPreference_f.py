"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceLifeCycleErrors.failedClonePersonPreference import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedClonePersonPreference_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedClonePersonPreference

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedClonePersonPreference
    target = PersonPreferenceTarget()
