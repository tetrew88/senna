"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceLifeCycleErrors.personPreferenceLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_personPreferenceLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonPreferenceLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonPreferenceLifeCycleError
    target = PersonPreferenceTarget()
