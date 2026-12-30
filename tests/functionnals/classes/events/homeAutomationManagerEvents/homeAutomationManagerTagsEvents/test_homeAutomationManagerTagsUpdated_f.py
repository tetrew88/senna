"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerTagsEvents.homeAutomationManagerTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationManagerTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationManagerTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationManagerTagsUpdated
    target = HomeAutomationManagerTarget()