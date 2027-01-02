"""extra import"""
import unittest

"""core imports"""
from classes.events.personPreferenceEvents.personPreferenceLifeCycleEvents.personPreferenceExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_personPreferenceExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonPreferenceExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonPreferenceExpired
    target = PersonPreferenceTarget()
