"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerStateErrors.homeAutomationManagerReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationManagerReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationManagerReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationManagerReadOnlyError
    target = HomeAutomationManagerTarget()