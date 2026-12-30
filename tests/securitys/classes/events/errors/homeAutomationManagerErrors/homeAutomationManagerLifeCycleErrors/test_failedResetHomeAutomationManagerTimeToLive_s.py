"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerLifeCycleErrors.failedResetHomeAutomationManagerTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetHomeAutomationManagerTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetHomeAutomationManagerTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetHomeAutomationManagerTimeToLive
    target = HomeAutomationManagerTarget()