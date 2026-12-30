"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerAccessEvents.homeAutomationManagerAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationManagerAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationManagerAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationManagerAccessEvent
    target = HomeAutomationManagerTarget()