"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerSerializationErrors.failedSerializeHomeAutomationManager import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeHomeAutomationManager_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeHomeAutomationManager

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeHomeAutomationManager
    target = HomeAutomationManagerTarget()