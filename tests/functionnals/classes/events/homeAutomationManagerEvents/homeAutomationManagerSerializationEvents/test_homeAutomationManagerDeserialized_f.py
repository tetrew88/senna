"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerSerializationEvents.homeAutomationManagerDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationManagerDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationManagerDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationManagerDeserialized
    target = HomeAutomationManagerTarget()