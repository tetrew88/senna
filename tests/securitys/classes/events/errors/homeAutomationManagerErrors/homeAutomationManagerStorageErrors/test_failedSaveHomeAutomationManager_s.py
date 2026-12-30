"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerStorageErrors.failedSaveHomeAutomationManager import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSaveHomeAutomationManager_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSaveHomeAutomationManager

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSaveHomeAutomationManager
    target = HomeAutomationManagerTarget()