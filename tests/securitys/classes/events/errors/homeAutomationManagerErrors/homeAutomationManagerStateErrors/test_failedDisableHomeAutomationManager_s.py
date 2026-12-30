"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerStateErrors.failedDisableHomeAutomationManager import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableHomeAutomationManager_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableHomeAutomationManager

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableHomeAutomationManager
    target = HomeAutomationManagerTarget()