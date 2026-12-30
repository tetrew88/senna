"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerComparisonEvents.homeAutomationManagerComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationManagerComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationManagerComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationManagerComparisonEvent
    target = HomeAutomationManagerTarget()