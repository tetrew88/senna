"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerTagsErrors.failedRemoveHomeAutomationManagerTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveHomeAutomationManagerTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveHomeAutomationManagerTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveHomeAutomationManagerTag
    target = HomeAutomationManagerTarget()