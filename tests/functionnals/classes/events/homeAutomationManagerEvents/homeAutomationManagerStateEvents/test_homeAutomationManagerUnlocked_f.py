"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerStateEvents.homeAutomationManagerUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationManagerUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationManagerUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationManagerUnlocked
    target = HomeAutomationManagerTarget()