"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerOperationErrors.failedOpenElementManager import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedOpenElementManager_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedOpenElementManager

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedOpenElementManager
    target = ElementManagerTarget()