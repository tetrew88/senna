"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerStateErrors.homeAutomationManagerReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationManagerReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationManagerReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationManagerReadOnlyError
    target = HomeAutomationManagerTarget()