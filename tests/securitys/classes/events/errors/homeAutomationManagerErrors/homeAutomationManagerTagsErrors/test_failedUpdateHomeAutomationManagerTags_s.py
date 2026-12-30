"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerTagsErrors.failedUpdateHomeAutomationManagerTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateHomeAutomationManagerTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateHomeAutomationManagerTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateHomeAutomationManagerTags
    target = HomeAutomationManagerTarget()