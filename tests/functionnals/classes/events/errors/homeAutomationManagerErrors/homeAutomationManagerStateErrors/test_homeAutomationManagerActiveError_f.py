"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerStateErrors.homeAutomationManagerActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationManagerActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationManagerActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationManagerActiveError
    target = HomeAutomationManagerTarget()