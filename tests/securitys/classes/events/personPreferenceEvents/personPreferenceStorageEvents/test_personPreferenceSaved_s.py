"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceStorageEvents.personPreferenceSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_personPreferenceSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonPreferenceSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonPreferenceSaved
    target = PersonPreferenceTarget()
