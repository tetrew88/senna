"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerStateErrors.failedLockHomeAutomationManager import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockHomeAutomationManager_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockHomeAutomationManager

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockHomeAutomationManager
    target = HomeAutomationManagerTarget()