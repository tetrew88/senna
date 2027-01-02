"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceStateErrors.personPreferenceLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_personPreferenceLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonPreferenceLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonPreferenceLockedError
    target = PersonPreferenceTarget()
