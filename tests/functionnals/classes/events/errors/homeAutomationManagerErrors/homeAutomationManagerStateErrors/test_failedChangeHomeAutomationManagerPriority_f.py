"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerStateErrors.failedChangeHomeAutomationManagerPriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeHomeAutomationManagerPriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeHomeAutomationManagerPriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeHomeAutomationManagerPriority
    target = HomeAutomationManagerTarget()