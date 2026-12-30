"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerLifeCycleEvents.homeAutomationManagerLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationManagerLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationManagerLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationManagerLifeCycleEvent
    target = HomeAutomationManagerTarget()