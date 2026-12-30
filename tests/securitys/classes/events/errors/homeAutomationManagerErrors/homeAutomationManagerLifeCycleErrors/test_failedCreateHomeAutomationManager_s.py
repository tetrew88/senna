"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerLifeCycleErrors.failedCreateHomeAutomationManager import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateHomeAutomationManager_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateHomeAutomationManager

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateHomeAutomationManager
    target = HomeAutomationManagerTarget()