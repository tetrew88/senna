"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerStorageErrors.failedUnregisterHomeAutomationManager import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterHomeAutomationManager_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterHomeAutomationManager

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterHomeAutomationManager
    target = HomeAutomationManagerTarget()