"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerLifeCycleErrors.homeAutomationManagerExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationManagerExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationManagerExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationManagerExpiredError
    target = HomeAutomationManagerTarget()