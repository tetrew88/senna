"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerLifeCycleErrors.failedCreateHomeAutomationManager import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateHomeAutomationManager_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateHomeAutomationManager

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateHomeAutomationManager
    target = HomeAutomationManagerTarget()