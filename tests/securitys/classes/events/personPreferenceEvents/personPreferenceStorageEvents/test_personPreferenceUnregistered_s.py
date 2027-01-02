"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceStorageEvents.personPreferenceUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_personPreferenceUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonPreferenceUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonPreferenceUnregistered
    target = PersonPreferenceTarget()
