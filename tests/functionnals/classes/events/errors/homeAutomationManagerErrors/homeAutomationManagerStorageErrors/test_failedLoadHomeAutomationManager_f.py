"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerStorageErrors.failedLoadHomeAutomationManager import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadHomeAutomationManager_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadHomeAutomationManager

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadHomeAutomationManager
    target = HomeAutomationManagerTarget()