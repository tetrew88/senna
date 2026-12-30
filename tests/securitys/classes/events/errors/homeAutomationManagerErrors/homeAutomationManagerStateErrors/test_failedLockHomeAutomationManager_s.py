"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerStateErrors.failedLockHomeAutomationManager import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockHomeAutomationManager_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockHomeAutomationManager

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockHomeAutomationManager
    target = HomeAutomationManagerTarget()