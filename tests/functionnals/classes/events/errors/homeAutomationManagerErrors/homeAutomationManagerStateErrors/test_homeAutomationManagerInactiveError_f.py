"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerStateErrors.homeAutomationManagerInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationManagerInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationManagerInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationManagerInactiveError
    target = HomeAutomationManagerTarget()