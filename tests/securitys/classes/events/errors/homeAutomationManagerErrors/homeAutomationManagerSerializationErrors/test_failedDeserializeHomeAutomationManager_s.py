"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerSerializationErrors.failedDeserializeHomeAutomationManager import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeHomeAutomationManager_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeHomeAutomationManager

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeHomeAutomationManager
    target = HomeAutomationManagerTarget()