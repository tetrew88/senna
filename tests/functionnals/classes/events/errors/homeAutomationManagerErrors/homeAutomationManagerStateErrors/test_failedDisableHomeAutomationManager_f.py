"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerStateErrors.failedDisableHomeAutomationManager import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableHomeAutomationManager_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableHomeAutomationManager

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableHomeAutomationManager
    target = HomeAutomationManagerTarget()