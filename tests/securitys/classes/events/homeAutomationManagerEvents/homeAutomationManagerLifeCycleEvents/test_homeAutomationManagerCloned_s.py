"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerLifeCycleEvents.homeAutomationManagerCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationManagerCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationManagerCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationManagerCloned
    target = HomeAutomationManagerTarget()