"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceAccessEvents.personPreferenceInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_personPreferenceInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonPreferenceInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonPreferenceInspected
    target = PersonPreferenceTarget()
