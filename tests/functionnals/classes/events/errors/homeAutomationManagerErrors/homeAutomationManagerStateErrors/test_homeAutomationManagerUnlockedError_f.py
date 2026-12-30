"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerStateErrors.homeAutomationManagerUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationManagerUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationManagerUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationManagerUnlockedError
    target = HomeAutomationManagerTarget()