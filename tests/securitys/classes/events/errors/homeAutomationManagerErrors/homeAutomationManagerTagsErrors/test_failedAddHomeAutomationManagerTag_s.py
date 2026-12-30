"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerTagsErrors.failedAddHomeAutomationManagerTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddHomeAutomationManagerTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddHomeAutomationManagerTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddHomeAutomationManagerTag
    target = HomeAutomationManagerTarget()