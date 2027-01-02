"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceLifeCycleErrors.personPreferenceExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_personPreferenceExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonPreferenceExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonPreferenceExpiredError
    target = PersonPreferenceTarget()
