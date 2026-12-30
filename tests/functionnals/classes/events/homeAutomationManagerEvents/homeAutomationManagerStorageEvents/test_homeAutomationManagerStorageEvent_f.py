"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerStorageEvents.homeAutomationManagerStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationManagerStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationManagerStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationManagerStorageEvent
    target = HomeAutomationManagerTarget()