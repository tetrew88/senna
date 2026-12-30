"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerStateErrors.homeAutomationManagerUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationManagerUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationManagerUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationManagerUnlockedError
    target = HomeAutomationManagerTarget()