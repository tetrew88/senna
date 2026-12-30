"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerOperationErrors.failedOpenHomeAutomationManager import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedOpenHomeAutomationManager_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedOpenHomeAutomationManager

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedOpenHomeAutomationManager
    target = HomeAutomationManagerTarget()