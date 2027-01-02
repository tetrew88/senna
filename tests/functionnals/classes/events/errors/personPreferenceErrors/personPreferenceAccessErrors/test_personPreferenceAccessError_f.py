"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceAccessErrors.personPreferenceAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_personPreferenceAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonPreferenceAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonPreferenceAccessError
    target = PersonPreferenceTarget()
