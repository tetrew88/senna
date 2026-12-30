"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerStateErrors.homeAutomationManagerActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationManagerActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationManagerActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationManagerActiveError
    target = HomeAutomationManagerTarget()