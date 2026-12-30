"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerOperationEvents.homeAutomationManagerOperationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationManagerOperationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationManagerOperationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationManagerOperationEvent
    target = HomeAutomationManagerTarget()