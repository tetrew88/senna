"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerStateErrors.failedUnlockHomeAutomationManager import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockHomeAutomationManager_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockHomeAutomationManager

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockHomeAutomationManager
    target = HomeAutomationManagerTarget()