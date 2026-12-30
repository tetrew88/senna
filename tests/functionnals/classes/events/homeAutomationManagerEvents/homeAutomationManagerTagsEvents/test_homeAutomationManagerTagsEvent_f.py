"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerTagsEvents.homeAutomationManagerTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationManagerTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationManagerTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationManagerTagsEvent
    target = HomeAutomationManagerTarget()