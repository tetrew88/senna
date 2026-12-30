"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerStateErrors.failedCheckHomeAutomationManagerConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckHomeAutomationManagerConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckHomeAutomationManagerConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckHomeAutomationManagerConformity
    target = HomeAutomationManagerTarget()