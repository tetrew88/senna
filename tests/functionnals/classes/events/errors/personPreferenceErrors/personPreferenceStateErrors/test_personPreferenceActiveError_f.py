"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceStateErrors.personPreferenceActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_personPreferenceActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonPreferenceActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonPreferenceActiveError
    target = PersonPreferenceTarget()
