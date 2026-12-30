"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerTagsErrors.homeAutomationManagerTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationManagerTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationManagerTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationManagerTagsError
    target = HomeAutomationManagerTarget()