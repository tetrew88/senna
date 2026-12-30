"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerAccessErrors.failedCheckHomeAutomationManagerChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckHomeAutomationManagerChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckHomeAutomationManagerChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckHomeAutomationManagerChecksum
    target = HomeAutomationManagerTarget()