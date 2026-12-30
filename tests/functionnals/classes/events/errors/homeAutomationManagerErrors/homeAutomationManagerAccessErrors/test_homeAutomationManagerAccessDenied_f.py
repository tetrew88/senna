"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerAccessErrors.homeAutomationManagerAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationManagerAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationManagerAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationManagerAccessDenied
    target = HomeAutomationManagerTarget()