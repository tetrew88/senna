"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerLifeCycleEvents.homeAutomationManagerLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationManagerLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationManagerLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationManagerLifeCycleEvent
    target = HomeAutomationManagerTarget()