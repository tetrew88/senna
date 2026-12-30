"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerStateErrors.failedActivateHomeAutomationManager import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateHomeAutomationManager_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateHomeAutomationManager

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateHomeAutomationManager
    target = HomeAutomationManagerTarget()