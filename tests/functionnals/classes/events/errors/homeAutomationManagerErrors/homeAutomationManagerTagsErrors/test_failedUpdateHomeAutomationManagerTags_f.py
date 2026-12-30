"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerTagsErrors.failedUpdateHomeAutomationManagerTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateHomeAutomationManagerTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateHomeAutomationManagerTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateHomeAutomationManagerTags
    target = HomeAutomationManagerTarget()