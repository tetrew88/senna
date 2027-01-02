"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceAccessEvents.personPreferenceInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_personPreferenceInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonPreferenceInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonPreferenceInspected
    target = PersonPreferenceTarget()
