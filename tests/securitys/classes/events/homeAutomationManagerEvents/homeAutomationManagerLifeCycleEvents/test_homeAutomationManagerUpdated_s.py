"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerLifeCycleEvents.homeAutomationManagerUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationManagerUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationManagerUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationManagerUpdated
    target = HomeAutomationManagerTarget()