"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerStateEvents.homeAutomationManagerDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationManagerDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationManagerDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationManagerDisabled
    target = HomeAutomationManagerTarget()