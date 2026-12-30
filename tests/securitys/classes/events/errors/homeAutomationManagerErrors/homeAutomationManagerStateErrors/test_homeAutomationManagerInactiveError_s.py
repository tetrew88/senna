"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerStateErrors.homeAutomationManagerInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationManagerInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationManagerInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationManagerInactiveError
    target = HomeAutomationManagerTarget()