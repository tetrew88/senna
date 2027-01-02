"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceOperationErrors.personPreferenceNotFound import *
from tests.commons.commonTargetEventTests_f import *

class Test_personPreferenceNotFound_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonPreferenceNotFound

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonPreferenceNotFound
    target = PersonPreferenceTarget()
