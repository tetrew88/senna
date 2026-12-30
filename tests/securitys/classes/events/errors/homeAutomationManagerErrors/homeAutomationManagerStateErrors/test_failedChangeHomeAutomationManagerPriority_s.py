"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerStateErrors.failedChangeHomeAutomationManagerPriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeHomeAutomationManagerPriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeHomeAutomationManagerPriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeHomeAutomationManagerPriority
    target = HomeAutomationManagerTarget()