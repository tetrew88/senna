"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerLifeCycleErrors.failedUpdateHomeAutomationManagerTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateHomeAutomationManagerTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateHomeAutomationManagerTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateHomeAutomationManagerTimeToLive
    target = HomeAutomationManagerTarget()