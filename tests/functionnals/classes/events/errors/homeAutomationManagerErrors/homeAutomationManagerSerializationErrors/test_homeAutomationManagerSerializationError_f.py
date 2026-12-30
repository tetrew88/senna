"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerSerializationErrors.homeAutomationManagerSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationManagerSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationManagerSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationManagerSerializationError
    target = HomeAutomationManagerTarget()