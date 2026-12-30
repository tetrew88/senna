"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerTagsErrors.homeAutomationManagerTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationManagerTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationManagerTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationManagerTagsError
    target = HomeAutomationManagerTarget()