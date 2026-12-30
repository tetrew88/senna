"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerOperationErrors.homeAutomationManagerOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationManagerOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationManagerOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationManagerOperationError
    target = HomeAutomationManagerTarget()