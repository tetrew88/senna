"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerTagsEvents.homeAutomationManagerTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationManagerTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationManagerTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationManagerTagsUpdated
    target = HomeAutomationManagerTarget()