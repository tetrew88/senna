"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceStorageEvents.personPreferenceLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_personPreferenceLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonPreferenceLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonPreferenceLoaded
    target = PersonPreferenceTarget()
