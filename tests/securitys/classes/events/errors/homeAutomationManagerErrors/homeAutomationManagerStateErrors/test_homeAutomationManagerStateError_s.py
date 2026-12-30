"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerStateErrors.homeAutomationManagerStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationManagerStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationManagerStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationManagerStateError
    target = HomeAutomationManagerTarget()