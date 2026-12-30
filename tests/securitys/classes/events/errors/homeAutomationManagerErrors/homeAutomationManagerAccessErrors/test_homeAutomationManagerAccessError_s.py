"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerAccessErrors.homeAutomationManagerAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationManagerAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationManagerAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationManagerAccessError
    target = HomeAutomationManagerTarget()