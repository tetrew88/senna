"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerStateErrors.homeAutomationManagerPriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationManagerPriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationManagerPriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationManagerPriorityError
    target = HomeAutomationManagerTarget()