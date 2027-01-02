"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceStateErrors.personPreferencePriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_personPreferencePriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonPreferencePriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonPreferencePriorityError
    target = PersonPreferenceTarget()
