"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerStorageErrors.failedRegisterHomeAutomationManager import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterHomeAutomationManager_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterHomeAutomationManager

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterHomeAutomationManager
    target = HomeAutomationManagerTarget()