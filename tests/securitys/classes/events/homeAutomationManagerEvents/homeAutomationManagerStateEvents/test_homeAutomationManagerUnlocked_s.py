"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerStateEvents.homeAutomationManagerUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationManagerUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationManagerUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationManagerUnlocked
    target = HomeAutomationManagerTarget()