"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerTagsErrors.failedRemoveHomeAutomationManagerTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveHomeAutomationManagerTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveHomeAutomationManagerTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveHomeAutomationManagerTag
    target = HomeAutomationManagerTarget()