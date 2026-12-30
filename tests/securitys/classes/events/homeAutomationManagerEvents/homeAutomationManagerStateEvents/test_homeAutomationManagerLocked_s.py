"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerStateEvents.homeAutomationManagerLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationManagerLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationManagerLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationManagerLocked
    target = HomeAutomationManagerTarget()