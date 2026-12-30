"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerAccessErrors.failedInspectHomeAutomationManager import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectHomeAutomationManager_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectHomeAutomationManager

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectHomeAutomationManager
    target = HomeAutomationManagerTarget()