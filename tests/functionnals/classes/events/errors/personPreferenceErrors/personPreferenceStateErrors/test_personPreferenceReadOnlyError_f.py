"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceStateErrors.personPreferenceReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_personPreferenceReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonPreferenceReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonPreferenceReadOnlyError
    target = PersonPreferenceTarget()
