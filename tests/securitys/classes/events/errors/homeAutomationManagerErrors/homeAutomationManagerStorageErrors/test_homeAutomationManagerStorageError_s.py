"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerStorageErrors.homeAutomationManagerStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationManagerStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationManagerStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationManagerStorageError
    target = HomeAutomationManagerTarget()