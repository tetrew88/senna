"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerStateErrors.failedDisableElementManager import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableElementManager_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableElementManager

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableElementManager
    target = ElementManagerTarget()