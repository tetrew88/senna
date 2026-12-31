"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerAccessErrors.failedInspectElementManager import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectElementManager_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectElementManager

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectElementManager
    target = ElementManagerTarget()