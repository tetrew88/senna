"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerOperationEvents.homeAutomationManagerOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationManagerOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationManagerOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationManagerOperationEvent
    target = HomeAutomationManagerTarget()