"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationStateEvents.applicationUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationUnlocked
    target = ApplicationTarget()
