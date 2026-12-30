"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerSerializationErrors.homeAutomationManagerSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationManagerSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationManagerSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationManagerSerializationError
    target = HomeAutomationManagerTarget()