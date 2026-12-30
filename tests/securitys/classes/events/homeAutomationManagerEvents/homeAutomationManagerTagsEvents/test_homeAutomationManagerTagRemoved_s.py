"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerTagsEvents.homeAutomationManagerTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationManagerTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationManagerTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationManagerTagRemoved
    target = HomeAutomationManagerTarget()