"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerAccessErrors.failedInspectElementManager import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectElementManager_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectElementManager

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectElementManager
    target = ElementManagerTarget()