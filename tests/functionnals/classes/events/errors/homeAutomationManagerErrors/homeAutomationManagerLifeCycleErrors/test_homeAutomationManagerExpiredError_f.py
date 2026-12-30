"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerLifeCycleErrors.homeAutomationManagerExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationManagerExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationManagerExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationManagerExpiredError
    target = HomeAutomationManagerTarget()