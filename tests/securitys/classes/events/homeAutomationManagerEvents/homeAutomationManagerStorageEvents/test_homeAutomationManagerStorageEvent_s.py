"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerStorageEvents.homeAutomationManagerStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationManagerStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationManagerStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationManagerStorageEvent
    target = HomeAutomationManagerTarget()