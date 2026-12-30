"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerLifeCycleEvents.homeAutomationManagerCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationManagerCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationManagerCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationManagerCreated
    target = HomeAutomationManagerTarget()