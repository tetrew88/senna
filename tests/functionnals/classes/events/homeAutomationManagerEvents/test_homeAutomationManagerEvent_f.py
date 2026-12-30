"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationManagerEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationManagerEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationManagerEvent
    target = HomeAutomationManagerTarget()