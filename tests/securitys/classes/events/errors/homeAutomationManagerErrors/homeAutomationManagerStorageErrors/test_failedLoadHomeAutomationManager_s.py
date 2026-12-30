"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerStorageErrors.failedLoadHomeAutomationManager import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadHomeAutomationManager_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadHomeAutomationManager

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadHomeAutomationManager
    target = HomeAutomationManagerTarget()