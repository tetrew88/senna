"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerTagsEvents.homeAutomationManagerTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationManagerTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationManagerTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationManagerTagsEvent
    target = HomeAutomationManagerTarget()