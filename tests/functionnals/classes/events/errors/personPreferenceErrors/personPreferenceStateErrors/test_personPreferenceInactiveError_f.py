"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceStateErrors.personPreferenceInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_personPreferenceInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonPreferenceInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonPreferenceInactiveError
    target = PersonPreferenceTarget()
