"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerStorageErrors.failedUnregisterHomeAutomationManager import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterHomeAutomationManager_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterHomeAutomationManager

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterHomeAutomationManager
    target = HomeAutomationManagerTarget()