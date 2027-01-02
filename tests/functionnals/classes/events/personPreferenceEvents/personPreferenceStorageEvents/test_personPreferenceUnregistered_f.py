"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceStorageEvents.personPreferenceUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_personPreferenceUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonPreferenceUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonPreferenceUnregistered
    target = PersonPreferenceTarget()
