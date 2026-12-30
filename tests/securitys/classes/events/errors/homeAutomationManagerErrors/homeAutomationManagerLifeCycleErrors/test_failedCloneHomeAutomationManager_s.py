"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerLifeCycleErrors.failedCloneHomeAutomationManager import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneHomeAutomationManager_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneHomeAutomationManager

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneHomeAutomationManager
    target = HomeAutomationManagerTarget()