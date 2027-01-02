"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceStateErrors.personPreferenceUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_personPreferenceUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonPreferenceUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonPreferenceUnlockedError
    target = PersonPreferenceTarget()
