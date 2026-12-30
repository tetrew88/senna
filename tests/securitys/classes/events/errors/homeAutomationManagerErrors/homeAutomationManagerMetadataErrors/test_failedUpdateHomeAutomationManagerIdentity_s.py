"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerMetadataErrors.failedUpdateHomeAutomationManagerIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateHomeAutomationManagerIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateHomeAutomationManagerIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateHomeAutomationManagerIdentity
    target = HomeAutomationManagerTarget()