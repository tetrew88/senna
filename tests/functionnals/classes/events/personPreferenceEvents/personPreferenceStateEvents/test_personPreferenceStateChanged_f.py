"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceStateEvents.personPreferenceStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_personPreferenceStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonPreferenceStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonPreferenceStateChanged
    target = PersonPreferenceTarget()
