"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerStateErrors.failedActivateElementManager import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateElementManager_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateElementManager

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateElementManager
    target = ElementManagerTarget()