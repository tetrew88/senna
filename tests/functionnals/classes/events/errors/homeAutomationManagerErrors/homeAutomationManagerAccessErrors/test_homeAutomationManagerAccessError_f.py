"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerAccessErrors.homeAutomationManagerAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationManagerAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationManagerAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationManagerAccessError
    target = HomeAutomationManagerTarget()