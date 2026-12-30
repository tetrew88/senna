"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerStorageEvents.homeAutomationManagerRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationManagerRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationManagerRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationManagerRegistered
    target = HomeAutomationManagerTarget()