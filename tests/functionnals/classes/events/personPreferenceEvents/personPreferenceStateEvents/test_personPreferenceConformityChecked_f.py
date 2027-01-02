"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceStateEvents.personPreferenceConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_personPreferenceConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonPreferenceConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonPreferenceConformityChecked
    target = PersonPreferenceTarget()
