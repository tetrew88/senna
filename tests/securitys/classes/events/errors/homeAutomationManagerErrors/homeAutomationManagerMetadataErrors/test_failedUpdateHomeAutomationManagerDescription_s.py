"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerMetadataErrors.failedUpdateHomeAutomationManagerDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateHomeAutomationManagerDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateHomeAutomationManagerDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateHomeAutomationManagerDescription
    target = HomeAutomationManagerTarget()