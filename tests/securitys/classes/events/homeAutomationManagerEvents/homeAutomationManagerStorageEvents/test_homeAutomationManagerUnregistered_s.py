"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerStorageEvents.homeAutomationManagerUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationManagerUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationManagerUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationManagerUnregistered
    target = HomeAutomationManagerTarget()