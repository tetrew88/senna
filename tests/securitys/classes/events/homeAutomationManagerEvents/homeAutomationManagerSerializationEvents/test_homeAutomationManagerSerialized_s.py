"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerSerializationEvents.homeAutomationManagerSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationManagerSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationManagerSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationManagerSerialized
    target = HomeAutomationManagerTarget()