"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerError import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationManagerError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationManagerError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationManagerError
    target = HomeAutomationManagerTarget()