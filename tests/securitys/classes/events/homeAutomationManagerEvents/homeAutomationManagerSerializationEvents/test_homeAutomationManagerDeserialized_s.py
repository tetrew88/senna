"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerSerializationEvents.homeAutomationManagerDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationManagerDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationManagerDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationManagerDeserialized
    target = HomeAutomationManagerTarget()