"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerStateErrors.homeAutomationManagerPriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationManagerPriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationManagerPriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationManagerPriorityError
    target = HomeAutomationManagerTarget()