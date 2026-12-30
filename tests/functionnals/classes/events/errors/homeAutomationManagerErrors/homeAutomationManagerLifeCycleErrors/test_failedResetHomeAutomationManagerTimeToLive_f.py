"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerLifeCycleErrors.failedResetHomeAutomationManagerTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetHomeAutomationManagerTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetHomeAutomationManagerTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetHomeAutomationManagerTimeToLive
    target = HomeAutomationManagerTarget()