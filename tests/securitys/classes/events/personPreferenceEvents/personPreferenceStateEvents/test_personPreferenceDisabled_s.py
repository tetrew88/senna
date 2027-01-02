"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceStateEvents.personPreferenceDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_personPreferenceDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonPreferenceDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonPreferenceDisabled
    target = PersonPreferenceTarget()
