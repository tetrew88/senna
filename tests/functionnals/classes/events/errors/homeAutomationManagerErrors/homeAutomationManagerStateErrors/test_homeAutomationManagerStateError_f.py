"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerStateErrors.homeAutomationManagerStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationManagerStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationManagerStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationManagerStateError
    target = HomeAutomationManagerTarget()