"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerTagsErrors.failedAddHomeAutomationManagerTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddHomeAutomationManagerTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddHomeAutomationManagerTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddHomeAutomationManagerTag
    target = HomeAutomationManagerTarget()