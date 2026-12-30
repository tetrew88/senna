"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerAccessErrors.failedCheckHomeAutomationManagerChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckHomeAutomationManagerChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckHomeAutomationManagerChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckHomeAutomationManagerChecksum
    target = HomeAutomationManagerTarget()