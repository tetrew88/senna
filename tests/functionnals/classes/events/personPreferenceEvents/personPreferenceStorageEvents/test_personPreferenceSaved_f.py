"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceStorageEvents.personPreferenceSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_personPreferenceSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonPreferenceSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonPreferenceSaved
    target = PersonPreferenceTarget()
