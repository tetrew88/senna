"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerStorageErrors.homeAutomationManagerStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationManagerStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationManagerStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationManagerStorageError
    target = HomeAutomationManagerTarget()