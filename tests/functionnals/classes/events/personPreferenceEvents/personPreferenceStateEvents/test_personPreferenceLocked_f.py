"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceStateEvents.personPreferenceLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_personPreferenceLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonPreferenceLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonPreferenceLocked
    target = PersonPreferenceTarget()
