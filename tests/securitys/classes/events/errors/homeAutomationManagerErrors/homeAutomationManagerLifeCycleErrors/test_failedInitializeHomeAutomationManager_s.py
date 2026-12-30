"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerLifeCycleErrors.failedInitializeHomeAutomationManager import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeHomeAutomationManager_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeHomeAutomationManager

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeHomeAutomationManager
    target = HomeAutomationManagerTarget()