"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceStorageEvents.personPreferenceLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_personPreferenceLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonPreferenceLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonPreferenceLoaded
    target = PersonPreferenceTarget()
