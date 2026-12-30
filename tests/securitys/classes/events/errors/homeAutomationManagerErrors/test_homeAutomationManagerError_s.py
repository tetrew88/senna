"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerError import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationManagerError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationManagerError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationManagerError
    target = HomeAutomationManagerTarget()