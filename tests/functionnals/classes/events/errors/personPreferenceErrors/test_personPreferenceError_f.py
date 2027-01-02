"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceError import *
from tests.commons.commonTargetEventTests_f import *

class Test_personPreferenceError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonPreferenceError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonPreferenceError
    target = PersonPreferenceTarget()
