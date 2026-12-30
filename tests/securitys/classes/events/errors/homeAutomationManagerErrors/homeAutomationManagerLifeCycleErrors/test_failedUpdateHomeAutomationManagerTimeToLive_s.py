"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerLifeCycleErrors.failedUpdateHomeAutomationManagerTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateHomeAutomationManagerTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateHomeAutomationManagerTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateHomeAutomationManagerTimeToLive
    target = HomeAutomationManagerTarget()