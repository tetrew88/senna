"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceOperationErrors.personPreferenceOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_personPreferenceOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonPreferenceOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonPreferenceOperationError
    target = PersonPreferenceTarget()
