"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceStorageEvents.personPreferenceRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_personPreferenceRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonPreferenceRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonPreferenceRegistered
    target = PersonPreferenceTarget()
