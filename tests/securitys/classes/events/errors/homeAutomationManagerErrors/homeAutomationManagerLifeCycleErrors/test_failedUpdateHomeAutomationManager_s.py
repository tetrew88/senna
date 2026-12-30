"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerLifeCycleErrors.failedUpdateHomeAutomationManager import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateHomeAutomationManager_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateHomeAutomationManager

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateHomeAutomationManager
    target = HomeAutomationManagerTarget()