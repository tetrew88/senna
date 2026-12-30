"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerStateErrors.homeAutomationManagerLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationManagerLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationManagerLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationManagerLockedError
    target = HomeAutomationManagerTarget()