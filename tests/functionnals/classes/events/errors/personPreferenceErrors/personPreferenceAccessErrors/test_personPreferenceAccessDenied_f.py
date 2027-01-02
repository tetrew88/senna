"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceAccessErrors.personPreferenceAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_personPreferenceAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonPreferenceAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonPreferenceAccessDenied
    target = PersonPreferenceTarget()
