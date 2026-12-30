"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerLifeCycleErrors.failedUpdateHomeAutomationManager import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateHomeAutomationManager_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateHomeAutomationManager

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateHomeAutomationManager
    target = HomeAutomationManagerTarget()