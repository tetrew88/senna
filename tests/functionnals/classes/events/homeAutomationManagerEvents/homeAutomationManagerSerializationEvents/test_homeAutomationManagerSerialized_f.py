"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerSerializationEvents.homeAutomationManagerSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationManagerSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationManagerSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationManagerSerialized
    target = HomeAutomationManagerTarget()