"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceLifeCycleErrors.personPreferenceExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_personPreferenceExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonPreferenceExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonPreferenceExpiredError
    target = PersonPreferenceTarget()
