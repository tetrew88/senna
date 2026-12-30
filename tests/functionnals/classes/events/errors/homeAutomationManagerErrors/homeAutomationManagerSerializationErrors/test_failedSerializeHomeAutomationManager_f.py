"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerSerializationErrors.failedSerializeHomeAutomationManager import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeHomeAutomationManager_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeHomeAutomationManager

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeHomeAutomationManager
    target = HomeAutomationManagerTarget()