"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationStateEvents.applicationUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationUnlocked
    target = ApplicationTarget()
