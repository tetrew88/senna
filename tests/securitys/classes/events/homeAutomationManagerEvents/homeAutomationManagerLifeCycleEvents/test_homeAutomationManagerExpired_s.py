"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerLifeCycleEvents.homeAutomationManagerExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationManagerExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationManagerExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationManagerExpired
    target = HomeAutomationManagerTarget()