"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerLifeCycleEvents.homeAutomationManagerInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationManagerInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationManagerInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationManagerInitialized
    target = HomeAutomationManagerTarget()