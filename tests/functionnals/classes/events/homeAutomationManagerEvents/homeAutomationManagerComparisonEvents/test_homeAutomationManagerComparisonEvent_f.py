"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerComparisonEvents.homeAutomationManagerComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationManagerComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationManagerComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationManagerComparisonEvent
    target = HomeAutomationManagerTarget()