"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerLifeCycleErrors.failedCloneHomeAutomationManager import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneHomeAutomationManager_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneHomeAutomationManager

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneHomeAutomationManager
    target = HomeAutomationManagerTarget()