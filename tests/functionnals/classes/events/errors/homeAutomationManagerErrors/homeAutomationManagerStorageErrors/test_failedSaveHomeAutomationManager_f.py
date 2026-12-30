"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerStorageErrors.failedSaveHomeAutomationManager import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveHomeAutomationManager_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveHomeAutomationManager

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveHomeAutomationManager
    target = HomeAutomationManagerTarget()