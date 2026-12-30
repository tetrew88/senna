"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerAccessErrors.homeAutomationManagerAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationManagerAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationManagerAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationManagerAccessDenied
    target = HomeAutomationManagerTarget()