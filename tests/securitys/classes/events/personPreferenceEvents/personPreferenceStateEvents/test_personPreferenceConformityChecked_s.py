"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceStateEvents.personPreferenceConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_personPreferenceConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonPreferenceConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonPreferenceConformityChecked
    target = PersonPreferenceTarget()
