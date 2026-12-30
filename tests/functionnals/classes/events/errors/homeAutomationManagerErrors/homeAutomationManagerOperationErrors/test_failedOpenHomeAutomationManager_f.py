"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerOperationErrors.failedOpenHomeAutomationManager import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedOpenHomeAutomationManager_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedOpenHomeAutomationManager

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedOpenHomeAutomationManager
    target = HomeAutomationManagerTarget()