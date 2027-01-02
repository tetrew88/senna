"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceStateErrors.personPreferenceStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_personPreferenceStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonPreferenceStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonPreferenceStateError
    target = PersonPreferenceTarget()
