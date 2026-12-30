"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerStorageErrors.failedRegisterHomeAutomationManager import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterHomeAutomationManager_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterHomeAutomationManager

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterHomeAutomationManager
    target = HomeAutomationManagerTarget()