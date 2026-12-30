"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerStorageEvents.homeAutomationManagerSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationManagerSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationManagerSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationManagerSaved
    target = HomeAutomationManagerTarget()