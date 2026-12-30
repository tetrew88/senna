"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerTagsEvents.homeAutomationManagerTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationManagerTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationManagerTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationManagerTagRemoved
    target = HomeAutomationManagerTarget()