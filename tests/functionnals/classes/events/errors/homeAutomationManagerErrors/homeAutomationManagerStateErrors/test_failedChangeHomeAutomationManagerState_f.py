"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerStateErrors.failedChangeHomeAutomationManagerState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeHomeAutomationManagerState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeHomeAutomationManagerState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeHomeAutomationManagerState
    target = HomeAutomationManagerTarget()