"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerStateEvents.homeAutomationManagerActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationManagerActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationManagerActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationManagerActivated
    target = HomeAutomationManagerTarget()