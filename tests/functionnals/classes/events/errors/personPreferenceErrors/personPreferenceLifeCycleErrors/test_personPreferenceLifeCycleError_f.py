"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceLifeCycleErrors.personPreferenceLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_personPreferenceLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonPreferenceLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonPreferenceLifeCycleError
    target = PersonPreferenceTarget()
