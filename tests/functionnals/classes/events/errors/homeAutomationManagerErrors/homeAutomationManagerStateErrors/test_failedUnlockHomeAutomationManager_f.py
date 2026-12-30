"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerStateErrors.failedUnlockHomeAutomationManager import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockHomeAutomationManager_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockHomeAutomationManager

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockHomeAutomationManager
    target = HomeAutomationManagerTarget()