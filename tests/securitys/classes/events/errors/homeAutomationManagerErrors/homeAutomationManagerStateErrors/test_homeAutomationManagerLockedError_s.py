"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerStateErrors.homeAutomationManagerLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationManagerLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationManagerLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationManagerLockedError
    target = HomeAutomationManagerTarget()