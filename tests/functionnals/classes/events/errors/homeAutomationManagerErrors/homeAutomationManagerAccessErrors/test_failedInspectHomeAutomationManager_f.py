"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerAccessErrors.failedInspectHomeAutomationManager import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectHomeAutomationManager_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectHomeAutomationManager

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectHomeAutomationManager
    target = HomeAutomationManagerTarget()