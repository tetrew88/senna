"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerStateEvents.homeAutomationManagerStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationManagerStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationManagerStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationManagerStateEvent
    target = HomeAutomationManagerTarget()