"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personPreferenceErrors.personPreferenceStateErrors.personPreferencePriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_personPreferencePriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonPreferencePriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonPreferencePriorityError
    target = PersonPreferenceTarget()
