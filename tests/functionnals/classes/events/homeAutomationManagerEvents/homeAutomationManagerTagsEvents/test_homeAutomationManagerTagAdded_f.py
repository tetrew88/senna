"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerTagsEvents.homeAutomationManagerTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationManagerTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationManagerTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationManagerTagAdded
    target = HomeAutomationManagerTarget()