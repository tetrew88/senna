"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceStorageEvents.personPreferenceRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_personPreferenceRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonPreferenceRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonPreferenceRegistered
    target = PersonPreferenceTarget()
